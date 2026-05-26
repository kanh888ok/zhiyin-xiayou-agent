from __future__ import annotations

import json
import os
import urllib.request
import urllib.error
from typing import Iterable

try:
    import streamlit as st
except Exception:  # Allows module import outside Streamlit.
    st = None


def _get_secret(name: str, default: str = "") -> str:
    """Read from Streamlit secrets first, then environment variables."""
    if st is not None:
        try:
            value = st.secrets.get(name, "")
            if value:
                return str(value)
        except Exception:
            pass
    return os.environ.get(name, default)


def llm_configured() -> bool:
    return bool(_get_secret("LLM_API_KEY"))


def provider_label() -> str:
    base_url = _get_secret("LLM_BASE_URL", "https://api.deepseek.com/v1")
    model = _get_secret("LLM_MODEL", "deepseek-chat")
    return f"{model} @ {base_url}"


def chat_completion(messages: list[dict], temperature: float = 0.7, max_tokens: int = 900) -> str:
    """Call an OpenAI-compatible chat completion endpoint.

    Required configuration:
    - LLM_API_KEY

    Optional configuration:
    - LLM_BASE_URL, default https://api.deepseek.com/v1
    - LLM_MODEL, default deepseek-chat

    Compatible with DeepSeek, Qwen DashScope OpenAI-compatible mode,
    SiliconFlow, OpenAI-compatible self-hosted gateways, etc.
    """
    api_key = _get_secret("LLM_API_KEY")
    if not api_key:
        raise RuntimeError("未配置 LLM_API_KEY。请在 Streamlit Secrets 或环境变量中设置。")

    base_url = _get_secret("LLM_BASE_URL", "https://api.deepseek.com/v1").rstrip("/")
    model = _get_secret("LLM_MODEL", "deepseek-chat")
    url = f"{base_url}/chat/completions"

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err = exc.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"大模型接口 HTTP {exc.code}: {err[:600]}") from exc
    except Exception as exc:
        raise RuntimeError(f"大模型接口调用失败：{exc}") from exc

    try:
        return body["choices"][0]["message"]["content"].strip()
    except Exception as exc:
        raise RuntimeError(f"大模型返回格式异常：{str(body)[:600]}") from exc


def generate_llm_answer(query: str, evidence_rows: Iterable[dict]) -> str:
    evidence_text = []
    for i, row in enumerate(evidence_rows, 1):
        title = row.get("title") or row.get("name") or f"资料{i}"
        category = row.get("category", row.get("type", ""))
        content = row.get("content") or row.get("description") or row.get("selling_points") or ""
        source = row.get("source_name") or row.get("data_type") or "本地资料库"
        evidence_text.append(f"[{i}] {title}｜{category}｜{content}｜来源：{source}")
    evidence = "\n".join(evidence_text) if evidence_text else "暂无检索证据。"

    system = (
        "你是‘知音虾游’汉阳文旅消费智能体。必须基于给定本地资料库证据回答，"
        "不要编造不存在的商户、价格、政策或官方承诺。回答要适合游客、商户或运营方直接使用。"
    )
    user = f"""
用户问题：{query}

本地资料库证据：
{evidence}

请输出：
1. 直接回答；
2. 可执行路线/动作；
3. 消费或运营建议；
4. 资料依据说明。
""".strip()
    return chat_completion([
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ])

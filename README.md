# 知音虾游｜汉阳文旅消费 AI 智能体

## 项目定位

“知音虾游”是面向汉阳区文旅消费场景的 AI 智能体系统，围绕知音文化、“一桥两山”、汉阳夜经济和小龙虾消费季，构建游客端、商户端、管理端三位一体的文旅消费运营智能体。

本项目选择 **场景落地类 / 知音文化与数字文旅 AI 应用方向**。核心目标不是单一问答，而是形成“游客服务 + 商户赋能 + 城市运营”的闭环。

## 核心功能

1. 游客端：个性化路线规划
2. 商户端：营销文案、短视频脚本、团购标题生成
3. 管理端：文旅运营建议、活动策划、热门路线分析
4. 知识库问答：RAG-lite 本地检索增强
5. 数据来源页：区分官方资料、公开 POI 线索和场景样例

## 技术路线

- 前端：Streamlit
- 数据：CSV 本地汉阳资料库
- 智能体：规则化多 Agent 工作流
- 检索：RAG-lite 关键词检索，返回来源与证据
- 后续可接入：百度千帆/文心 API、向量数据库、地图/天气工具、真实商户活动数据

## 快速运行

```bash
pip install -r requirements.txt
streamlit run app.py
```

Windows：

```powershell
./run_windows.ps1
```

或双击：

```bash
run_windows.bat
```

## 文件说明

- `app.py`：主程序
- `src/recommender.py`：路线与商户推荐逻辑
- `src/generators.py`：路线、商户、管理端文本生成逻辑
- `src/retrieval.py`：RAG-lite 本地知识库检索
- `data/hanyang_spots.csv`：汉阳景点/文旅资源资料库
- `data/hanyang_merchants.csv`：商户样例与公开 POI 线索
- `data/sample_events.csv`：活动主题样例
- `data/hanyang_routes.csv`：路线模板
- `data/hanyang_sources.csv`：数据来源表
- `project_proposal.md`：项目申报书草稿
- `pitch_script.md`：3分钟路演稿草稿
- `SUBMISSION_FORM_TEXT.md`：报名表可复制文本
- `SUBMISSION_CHECKLIST.md`：提交检查表
- `DEMO_TEST_REPORT.md`：Demo 自测报告

## 参赛包装关键词

知音文化、小龙虾消费季、夜经济、文旅引流、商户赋能、城市运营、多智能体协同、可复制推广。

## 当前状态

该版本是可运行完整 MVP。可用于初筛和录屏展示。若目标是稳拿优胜奖或冲三等奖，建议补齐 3 分钟演示视频、10 页以内路演 PPT，并部署一个可访问 Demo 链接。

## 本轮增强内容

- 新增「一键演示」页：60 秒完成游客端、商户端、管理端、知识库问答四个流程。
- 新增「可交互链接」页：用于模拟部署后评委打开链接的访问体验。
- 新增 `deploy/interactive_landing_mock.html`：无需后端即可打开的静态交互入口 Mock。
- 新增 `deploy/DEPLOY_GUIDE.md`：Streamlit Cloud / AI Studio / 服务器部署说明。
- 新增 `demo_video_script_3min.md`：3 分钟录屏讲稿。
- 新增 `zhiyin_xiayou_pitch_deck.pptx`：路演 PPT。

## 推荐提交组合

1. 运行 Demo 或部署链接。
2. 3 分钟录屏视频。
3. 路演 PPT：`zhiyin_xiayou_pitch_deck.pptx`。
4. 项目申报文字：`SUBMISSION_FORM_TEXT.md`。
5. 数据来源说明：`data/README_data_sources.md`。

## 真实大模型 API 接入

本项目已支持 OpenAI-compatible Chat Completions 接口。部署后在 Streamlit Cloud 的 **App settings → Secrets** 中填写：

```toml
LLM_API_KEY = "你的真实 Key"
LLM_BASE_URL = "https://api.deepseek.com/v1"
LLM_MODEL = "deepseek-chat"
```

也可切换为通义千问兼容接口：

```toml
LLM_API_KEY = "你的 DashScope Key"
LLM_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
LLM_MODEL = "qwen-plus"
```

不要把真实 Key 写入代码、README 或公开 GitHub 仓库。

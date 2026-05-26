
from __future__ import annotations

import pandas as pd

def generate_route_text(timeline: list[dict], merchants: pd.DataFrame, companion: str, budget: str, interests: list[str]) -> str:
    lines = []
    lines.append("### 个性化行程")
    for i, item in enumerate(timeline, start=1):
        lines.append(f"**{i}. {item['time']}｜{item['place']}**")
        lines.append(f"- 推荐理由：{item['reason']}")
    if not merchants.empty:
        lines.append("\n### 消费推荐")
        for _, m in merchants.iterrows():
            lines.append(f"- **{m['name']}**（{m['category']}，人均约 {m['avg_price']} 元）：{m['selling_points']}")
    lines.append("\n### 传播文案")
    interest_text = "、".join(interests) if interests else "知音文化与汉阳夜游"
    lines.append(f"> 今天在汉阳，把{interest_text}串成一条路线：先遇知音，再看江景，最后用一顿热辣小龙虾收尾。")
    lines.append("\n### 适配人群")
    lines.append(f"- 同行场景：{companion}")
    lines.append(f"- 预算偏好：{budget}")
    return "\n".join(lines)

def generate_merchant_plan(shop_type: str, location: str, avg_price: str, target: str, goal: str) -> str:
    return f"""
### 商户引流方案

**店铺定位**：{location}附近的{shop_type}，面向{target}，客单价约{avg_price}元。  
**营销目标**：{goal}

#### 1. 团购标题
- 晴川夜景后，来一份汉阳知音小龙虾
- 白天遇知音，晚上嘬虾子
- 汉阳夜游收尾站：江景、朋友和热辣小龙虾

#### 2. 活动设计
- 凭古琴台/晴川阁/汉阳造打卡照片，到店享指定套餐优惠。
- 设置“知音双人餐”“夜游四人餐”“游客打卡套餐”三类组合。
- 周五至周日晚间强化“夜游后 10 分钟到店”话术。

#### 3. 短视频脚本
开头 3 秒：  
“来汉阳别只看江景，真正懂玩的人会这样安排晚上。”

中段：  
“先去晴川阁看长江夜色，再沿线到店吃小龙虾。人均{avg_price}元左右，适合{target}。”

结尾：  
“这个夏天，来汉阳先遇知音，再嘬虾子。”

#### 4. 小红书文案
标题：汉阳夜游后，我找到了这家适合收尾的小龙虾店  
正文：晴川阁的风、长江边的灯、再加一盆热辣小龙虾，这条路线很适合{target}。建议傍晚出发，先打卡再吃饭，体验感更完整。
""".strip()

def generate_manager_report(profile: str, season: str, objective: str) -> str:
    return f"""
### 文旅运营建议

**目标场景**：{season}  
**重点客群**：{profile}  
**运营目标**：{objective}

#### 1. 推荐主题
**“知音夜游 + 龙虾消费 + 江景打卡”城市消费路线**

#### 2. 推荐线路
古琴台知音文化打卡 → 晴川阁江景夜游 → 钟家村/晴川阁周边小龙虾消费 → 汉阳造内容传播打卡

#### 3. 运营动作
- 组织“凭景点打卡享商户优惠”的联动活动。
- 建立“知音文化 + 小龙虾消费季”主题路线页。
- 引导商户统一使用“白天遇知音，晚上嘬虾子”的传播口径。
- 对情侣、亲子、外地游客分别生成差异化路线。

#### 4. 数据指标
- 路线点击量
- 商户券核销量
- 夜间消费转化率
- 小红书/抖音内容发布量
- 热门路线复用次数

#### 5. 可复制性
该模式可迁移到其他城区，只需替换区域知识库、商户库和活动库，即可形成新的城市文旅消费智能体。
""".strip()

def generate_pitch_summary() -> str:
    return """
“知音虾游”不是普通 AI 导游，而是面向游客、商户和管理方的城市文旅消费运营智能体。系统以汉阳知音文化为内容底座，以小龙虾消费季和夜经济为转化场景，通过 RAG 知识库、多智能体工作流和内容生成能力，把“去哪玩、去哪吃、怎么传播、怎么运营”串成闭环，形成可复制到其他城区的 AI 文旅解决方案。
""".strip()

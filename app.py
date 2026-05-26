import streamlit as st
import pandas as pd
from datetime import datetime

from src.recommender import recommend_spots, recommend_merchants, make_timeline, load_spots, load_merchants, load_events
from src.generators import generate_route_text, generate_merchant_plan, generate_manager_report, generate_pitch_summary
from src.retrieval import keyword_retrieve, grounded_answer
from src.llm_client import llm_configured, provider_label, generate_llm_answer

st.set_page_config(page_title="知音虾游 AI 智能体", page_icon="🦞", layout="wide")

st.markdown("""
<style>
:root { --cray:#b91c1c; --ink:#1f2937; --soft:#fff7ed; --gold:#f59e0b; --green:#0f766e; }
.block-container { padding-top: 1.3rem; padding-bottom: 2rem; }
.hero { background: linear-gradient(120deg,#7f1d1d 0%,#b91c1c 42%,#f97316 100%); border-radius:24px; padding:30px 34px; color:white; box-shadow:0 18px 45px rgba(127,29,29,.22); }
.hero h1 { font-size:42px; line-height:1.1; margin:0 0 8px 0; }
.hero p { font-size:18px; margin:0; opacity:.96; }
.badge { display:inline-block; padding:6px 12px; border-radius:999px; background:rgba(255,255,255,.18); border:1px solid rgba(255,255,255,.35); margin-right:8px; margin-bottom:10px; font-size:14px; }
.metric-card { background:#ffffff; border:1px solid #f3e8d5; border-radius:18px; padding:18px; min-height:124px; box-shadow:0 10px 28px rgba(17,24,39,.06); }
.metric-card h3 { font-size:32px; margin:0; color:var(--cray); }
.metric-card p { margin:4px 0 0 0; color:#374151; }
.flow { background:#fff7ed; border-left:5px solid #f97316; border-radius:14px; padding:14px 16px; margin:8px 0; color:#1f2937; }
.agent-step { background:#f9fafb; border:1px solid #e5e7eb; border-radius:16px; padding:14px 16px; margin-bottom:10px; }
.agent-step b { color:#b91c1c; }
.demo-link { background:#ecfeff; border:1px solid #99f6e4; border-radius:16px; padding:16px; font-family:monospace; color:#0f766e; }
.footer-note { color:#6b7280; font-size:13px; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div>
    <span class="badge">场景落地类</span><span class="badge">知音文化</span><span class="badge">小龙虾消费季</span><span class="badge">文旅运营 Agent</span>
  </div>
  <h1>知音虾游｜汉阳文旅消费 AI 智能体</h1>
  <p>把“高山流水遇知音”、汉阳江景夜游、小龙虾消费和商户引流串成一个可交互、可运营、可复制的城市消费智能体。</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("演示控制台")
    st.write("游客服务 + 商户赋能 + 文旅运营")
    st.write("知音文化 / 一桥两山 / 小龙虾消费季 / 汉阳夜经济")
    st.divider()
    demo_mode = st.toggle("路演模式：展开 Agent 过程", value=True)
    if llm_configured():
        st.success(f"真实大模型 API 已启用：{provider_label()}")
    else:
        st.warning("未配置真实大模型 API：当前使用规则化 Agent + RAG-lite。")
    st.markdown("**当前状态**：汉阳公开资料库 + 多 Agent 工作流 + RAG-lite 检索；配置 API Key 后可启用真实大模型回答。")
    st.markdown("**后续接口**：地图、天气、券核销、商户活动数据。")

colA, colB, colC, colD = st.columns(4)
with colA:
    st.markdown('<div class="metric-card"><h3>3端</h3><p>游客端、商户端、管理端闭环</p></div>', unsafe_allow_html=True)
with colB:
    st.markdown('<div class="metric-card"><h3>7类</h3><p>文化、路线、消费、内容、运营等 Agent 能力</p></div>', unsafe_allow_html=True)
with colC:
    st.markdown('<div class="metric-card"><h3>本地</h3><p>汉阳景点、商圈、活动、商户样例资料库</p></div>', unsafe_allow_html=True)
with colD:
    st.markdown('<div class="metric-card"><h3>可复制</h3><p>替换区域知识库即可迁移到其他城区</p></div>', unsafe_allow_html=True)

st.write("")
tab0, tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "一键演示", "游客行程规划", "商户营销助手", "管理端运营", "知识库问答", "可交互链接", "资料库", "数据来源", "项目说明"
])

with tab0:
    st.subheader("路演一键演示：游客 → 商户 → 管理方 → 知识库")
    scene = st.selectbox("选择演示剧本", [
        "情侣夜游：古琴台 + 晴川阁 + 小龙虾",
        "外地游客半日游：知音文化 + 汉阳造 + 江景",
        "周末运营：小龙虾消费季 + 夜经济引流",
    ])
    if st.button("运行 60 秒路演剧本", type="primary"):
        st.markdown("#### 1. 游客侧：把分散资源变成一条可执行路线")
        route_df = recommend_spots(["知音文化", "江景夜游", "小龙虾", "拍照打卡"], True, True, 4.0)
        merchants = recommend_merchants(route_df, True, "中等预算", "情侣")
        timeline = make_timeline(route_df, "18:00")
        st.markdown(generate_route_text(timeline, merchants, "情侣", "中等预算", ["知音文化", "江景夜游", "小龙虾"]))
        st.markdown("#### 2. 商户侧：把景点客流转成消费动作")
        st.markdown(generate_merchant_plan("小龙虾店", "晴川阁", "90", "外地游客和年轻情侣", "承接夜游客流，提高周末晚间到店率"))
        st.markdown("#### 3. 管理侧：把单点活动变成城市运营方案")
        st.markdown(generate_manager_report("年轻情侣", "小龙虾消费季", "提升夜间消费"))
        st.markdown("#### 4. 知识库侧：可追溯资料来源")
        hits = keyword_retrieve("晴川阁 小龙虾 夜游 知音文化", top_k=5)
        st.dataframe(hits, use_container_width=True)

with tab1:
    st.subheader("游客端：个性化汉阳路线生成")
    col1, col2, col3 = st.columns(3)
    with col1:
        start = st.text_input("出发地点", "钟家村")
        start_time = st.text_input("出发时间 HH:MM", "18:00")
        hours = st.slider("可游玩时长（小时）", 2.0, 10.0, 4.0, 0.5)
    with col2:
        budget = st.selectbox("预算", ["低预算", "中等预算", "高预算"], key="budget_main")
        companion = st.selectbox("同行人", ["情侣", "亲子家庭", "朋友聚会", "外地游客", "商务接待"])
        want_lobster = st.checkbox("想吃小龙虾", value=True)
    with col3:
        want_night = st.checkbox("偏好夜游", value=True)
        interests = st.multiselect(
            "兴趣标签",
            ["知音文化", "江景夜游", "小龙虾", "汉阳造", "拍照打卡", "亲子", "历史文化", "城市漫步"],
            default=["知音文化", "江景夜游", "小龙虾"]
        )
    if st.button("生成路线", type="primary"):
        if demo_mode:
            with st.expander("Agent 执行日志", expanded=True):
                steps = [
                    f"意图识别：游客行程规划",
                    f"约束解析：起点={start}，出发={start_time}，时长={hours}小时，预算={budget}，同行={companion}",
                    f"知识检索：兴趣={interests}，夜游={want_night}，小龙虾={want_lobster}",
                    "路线规划：按标签匹配、停留时间和文化锚点排序",
                    "消费推荐：按路线邻近、小龙虾偏好和预算匹配商户样例",
                    "内容生成：输出路线、消费建议和传播文案",
                ]
                for i, s in enumerate(steps, 1):
                    st.markdown(f'<div class="agent-step"><b>Step {i}</b>｜{s}</div>', unsafe_allow_html=True)
        route_df = recommend_spots(interests, want_night, want_lobster, hours)
        merchants = recommend_merchants(route_df, want_lobster, budget, companion)
        timeline = make_timeline(route_df, start_time)
        st.markdown(generate_route_text(timeline, merchants, companion, budget, interests))
        st.download_button("下载这条路线为 Markdown", generate_route_text(timeline, merchants, companion, budget, interests), file_name="zhiyin_xiayou_route.md")
        st.divider()
        st.markdown("#### 路线命中的知识库记录")
        st.dataframe(route_df[["name", "type", "duration_min", "best_time", "description", "source_name"]], use_container_width=True)
        st.markdown("#### 推荐消费节点")
        st.dataframe(merchants[["name", "category", "nearby", "avg_price", "selling_points", "data_type"]], use_container_width=True)

with tab2:
    st.subheader("商户端：AI 营销与引流 Agent")
    col1, col2 = st.columns(2)
    with col1:
        shop_type = st.text_input("店铺类型", "小龙虾店")
        location = st.text_input("所在位置", "晴川阁")
        avg_price = st.text_input("人均价格", "90")
    with col2:
        target = st.text_input("目标客群", "外地游客和年轻情侣")
        goal = st.text_input("活动目标", "承接夜游客流，提高周末晚间到店率")
    if st.button("生成商户方案", type="primary"):
        if demo_mode:
            st.markdown('<div class="flow">Agent 路径：商户画像 → 附近文旅资源匹配 → 客群话术 → 团购标题/短视频脚本/小红书文案。</div>', unsafe_allow_html=True)
        plan = generate_merchant_plan(shop_type, location, avg_price, target, goal)
        st.markdown(plan)
        st.download_button("下载商户方案", plan, file_name="merchant_marketing_plan.md")

with tab3:
    st.subheader("管理端：文旅消费运营 Agent")
    col1, col2, col3 = st.columns(3)
    with col1:
        profile = st.selectbox("重点客群", ["年轻情侣", "亲子家庭", "外地游客", "大学生", "商务接待"])
    with col2:
        season = st.selectbox("运营场景", ["小龙虾消费季", "周末夜经济", "五一/端午假期", "暑期文旅", "城市宣传周"])
    with col3:
        objective = st.selectbox("运营目标", ["提升夜间消费", "提高游客停留时间", "增强城市传播", "商户联动引流", "打造爆款路线"])
    if st.button("生成运营建议", type="primary"):
        if demo_mode:
            st.markdown('<div class="flow">Agent 路径：客群识别 → 季节场景 → 文旅资源组合 → 商户联动 → 指标体系。</div>', unsafe_allow_html=True)
        report = generate_manager_report(profile, season, objective)
        st.markdown(report)
        st.download_button("下载运营建议", report, file_name="hanyang_operation_report.md")
        st.divider()
        st.write("样例活动库")
        st.dataframe(load_events(), use_container_width=True)

with tab4:
    st.subheader("知识库问答：RAG + 真实大模型 API")
    query = st.text_input("输入问题", "晴川阁和小龙虾夜游怎么组合成路线？")
    top_k = st.slider("检索条数", 3, 10, 5)
    use_llm = st.checkbox("启用真实大模型生成回答（需要配置 LLM_API_KEY）", value=llm_configured())
    if llm_configured():
        st.caption(f"当前模型：{provider_label()}")
    else:
        st.caption("未检测到 LLM_API_KEY。部署到 Streamlit Cloud 后，在 App settings → Secrets 中填写即可启用。")
    if st.button("检索并生成回答", type="primary"):
        hits = keyword_retrieve(query, top_k=top_k)
        if use_llm and llm_configured():
            try:
                rows = hits.to_dict(orient="records") if not hits.empty else []
                st.markdown(generate_llm_answer(query, rows))
            except Exception as exc:
                st.error(f"真实大模型调用失败：{exc}")
                st.markdown("#### 已切换为本地 RAG-lite 回答")
                st.markdown(grounded_answer(query, top_k=top_k))
        else:
            st.markdown(grounded_answer(query, top_k=top_k))
        if not hits.empty:
            st.markdown("#### 检索到的本地资料依据")
            st.dataframe(hits, use_container_width=True)

with tab5:
    st.subheader("可交互访问链接：部署后评委看到的入口")
    st.markdown("这个页面用于模拟部署后首页体验。正式提交时，把下面的示例地址替换成 Streamlit Cloud、AI Studio 或服务器链接。")
    demo_url = st.text_input("展示链接", "https://zhiyin-xiayou.streamlit.app")
    st.markdown(f'<div class="demo-link">{demo_url}</div>', unsafe_allow_html=True)
    st.markdown("#### 链接打开后的推荐交互路径")
    st.markdown("1. 选择「一键演示」→ 点击运行 60 秒路演剧本。  \n2. 进入「游客行程规划」→ 输入情侣夜游、小龙虾、中等预算。  \n3. 进入「商户营销助手」→ 生成晴川阁附近小龙虾店引流方案。  \n4. 进入「管理端运营」→ 生成小龙虾消费季活动运营建议。  \n5. 进入「知识库问答」→ 展示本地资料检索和回答来源。")
    st.markdown("#### 给评委的 30 秒说明")
    st.info("本 Demo 不是普通聊天页面，而是游客、商户、管理方三端闭环的 AI 智能体。入口清晰、任务可点、输出可下载、资料可追溯，适合比赛初筛和路演展示。")

with tab6:
    st.subheader("本地汉阳资料库")
    st.write("景点/文旅资源")
    st.dataframe(load_spots(), use_container_width=True)
    st.write("商户样例库")
    st.dataframe(load_merchants(), use_container_width=True)
    st.write("活动样例库")
    st.dataframe(load_events(), use_container_width=True)

with tab7:
    st.subheader("数据来源与真实性说明")
    st.markdown("官方资料优先；商户 POI 仅作为公开线索或场景样例，不声称为官方商户库。")
    try:
        sources = pd.read_csv("data/hanyang_sources.csv")
        st.dataframe(sources, use_container_width=True)
    except Exception as exc:
        st.warning(f"数据源文件读取失败：{exc}")

with tab8:
    st.subheader("项目说明")
    st.markdown(generate_pitch_summary())
    st.markdown("""
### Agent 工作流
1. 意图识别 Agent：判断用户属于游客、商户还是管理方。  
2. 汉阳知识检索 Agent：检索本地景点、文化、商户、活动信息。  
3. 路线规划 Agent：根据时间、预算、兴趣、同行人生成路线。  
4. 消费推荐 Agent：匹配小龙虾、夜游、商圈和商户活动。  
5. 内容生成 Agent：生成短视频脚本、小红书文案、团购标题。  
6. 运营分析 Agent：生成活动策划和推广复制建议。  
7. 安全与真实性 Agent：区分官方资料、公开 POI、场景样例，避免虚假承诺。  

### 当前 Demo 边界
- 当前版本可离线运行，便于初筛和路演演示。  
- 配置 LLM_API_KEY 后，知识库问答页可调用真实大模型 API 生成自然回答。  
- 当前版本未绑定真实订单、地图导航、支付券核销和实时商户库存。  
- 后续可继续接入地图/天气接口和真实商户活动数据。  
""")

st.caption(f"© {datetime.now().year} 知音虾游 Demo｜场景落地类 AI Agent 作品｜资料来源见数据来源页")

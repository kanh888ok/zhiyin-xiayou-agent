# 知音虾游 Demo 部署指南

## 方案 A：Streamlit Cloud
1. 把本项目上传到 GitHub 仓库。
2. 登录 Streamlit Cloud，选择该仓库。
3. Main file path 填写：`app.py`。
4. Python 版本选择 3.10 或 3.11。
5. 部署成功后，把链接填入比赛报名表。

## 方案 B：百度 AI Studio
1. 新建项目，上传本目录全部文件。
2. 在 Notebook 终端运行：
   ```bash
   pip install -r requirements.txt
   streamlit run app.py --server.port 8501 --server.address 0.0.0.0
   ```
3. 若平台支持外部访问，复制访问地址；若不支持，录制 3 分钟演示视频作为替代。

## 方案 C：服务器 / 云主机
```bash
pip install -r requirements.txt
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

## 评委推荐访问路径
1. 首页看项目定位。
2. 点击「一键演示」。
3. 依次查看游客端、商户端、管理端、知识库问答。
4. 查看「数据来源」验证资料真实性。

## 兜底静态入口
`deploy/interactive_landing_mock.html` 是无需后端的静态交互页，可用于 PPT 或视频中展示“访问链接打开后的交互感”。正式参赛仍建议提交 Streamlit 链接或录屏。

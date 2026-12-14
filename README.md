# 基于 LangChain 的 RAG 知识库问答系统

## 项目简介
这是一个基于大语言模型和 RAG（检索增强生成）技术的本地知识库问答系统。有效解决大模型在垂直领域知识匮乏与“幻觉”问题。

## 技术栈
- 核心框架：Python, LangChain
- 向量数据库：Chroma
- 前端交互：Streamlit
- 模型：大模型 API (如通义千问)

## 核心功能
1. 支持上传 TXT/CSV/PDF 等多种格式文档，并进行切分。
2. 将文本向量化并持久化存储到 Chroma 数据库中。
3. 编写语义检索逻辑召回 Top-K 切片，结合 PromptTemplate 构建上下文。
4. 使用 Streamlit 搭建 Web 界面，实现流式输出 (Streaming) 的问答交互。

## 如何运行
1. 安装依赖：`pip install langchain chromadb streamlit ...` (把你用到的库写上)
2. 配置你的大模型 API Key（在 config_data.py 中配置）。
3. 运行主程序：`streamlit run app_qa.py`
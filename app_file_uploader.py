"""
基于Streamlit完成WEB网页上传服务

Streamlit: 当WEB页面元素发生变化，则代码重新执行一遍
"""

import streamlit as st
from knowledge_base import KnowledgeBaseService
import time

# 添加网页标题
st.title("知识库更新服务")


# file_uploader 文件上传框
uploader_file = st.file_uploader(
    "请上传TXT文件",
    type=['txt'], # 允许上传的文件类型
    accept_multiple_files=False,  # False : 一次只接受一个文件上传
)  # 得到上传的文件

# session_state就是一个字典
if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if uploader_file is not None:
    # 提取文件的信息
    file_name = uploader_file.name # 文件名
    file_type = uploader_file.type # 文件类型
    file_size = uploader_file.size / 1024  # 文件大小 KB

    # 一级标题
    st.subheader(f"文件名：{file_name}")
    # 显示内容
    st.write(f"格式：{file_type} | 大小：{file_size:.2f} KB")

    # getvalue -> 得到字节数组bytes -> decode('utf-8') 得到字符串
    text = uploader_file.getvalue().decode("utf-8")

    with st.spinner("载入知识库中..."): # 在spinner内的代码执行过程中，会有一个转圈动画
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(text,file_name)
        st.write(result)
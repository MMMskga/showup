import streamlit as st

# 设置页面
st.set_page_config(page_title="AI CourseMate 课程助手", layout="wide")

# 1. 模拟侧边栏：界面完全保留
st.sidebar.title("课程知识库")
st.sidebar.button("知识库管理")
st.sidebar.button("系统设置")

# 2. 模拟主对话窗口：只显示静态文本，不调用模型
st.title("🎓 AI CourseMate 课程智能助教")

# 模拟历史对话（静态展示）
st.chat_message("user").write("请帮我解释一下什么叫神经网络？")
st.chat_message("assistant").write("（此处应为模型回答）")

# 3. 模拟输入框：用户输入后不触发任何后端调用
user_input = st.chat_input("在此输入您的问题...")

if user_input:
    # 直接在前端展示输入，但不进行任何处理
    st.chat_message("user").write(user_input)
    # 模拟一个静态回复，避免调用后端导致报错
    st.chat_message("assistant").write("404")
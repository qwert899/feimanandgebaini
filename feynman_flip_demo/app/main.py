import streamlit as st
import requests
import os
from dotenv import load_dotenv  # 添加环境变量加载

load_dotenv()  # 加载 .env 文件

# 从环境变量读取 API 地址
API_URL = os.getenv("API_URL", "http://localhost:8000")  # 支持环境变量配置

st.set_page_config(page_title="费曼学习法 + 哥白尼翻转", layout="wide")
st.title("🧠 大模型辅助学习 Demo")
st.markdown("### 体验 **费曼学习法** + **哥白尼翻转**")

# 用户输入
topic = st.text_input("请输入你想学习的知识点", "")

# 费曼学习法
user_explanation = st.text_area("请用简单语言解释这个知识点", "", height=150)
if st.button("提交解释并获取评估"):
    if not user_explanation:
        st.warning("请先输入你的解释")
    else:
        with st.spinner("评估中..."):
            try:
                res = requests.post(
                    f"{API_URL}/feynman",
                    json={"topic": topic, "user_explanation": user_explanation},
                    timeout=30
                )
                res.raise_for_status()
                st.subheader("🧠 评估结果")
                st.text(res.json()["response"])
            except requests.exceptions.Timeout:
                st.error("请求超时，请稍后再试")
            except requests.exceptions.RequestException as e:
                st.error(f"API调用失败: {str(e)}")
            except Exception as e:
                st.error(f"调用失败: {e}")

# 哥白尼翻转
user_solution = st.text_area("请站在创造者视角提出解决方案", "", height=150)
if st.button("提交方案并获取评估"):
    if not user_solution:
        st.warning("请先输入你的解决方案")
    else:
        with st.spinner("评估中..."):
            try:
                res = requests.post(
                    f"{API_URL}/copernicus",
                    json={"topic": topic, "user_solution": user_solution},
                    timeout=30
                )
                res.raise_for_status()
                st.subheader("🎭 评估结果") 
                st.text(res.json()["response"])
            except requests.exceptions.Timeout:
                st.error("请求超时，请稍后再试")
            except requests.exceptions.RequestException as e:
                st.error(f"API调用失败: {str(e)}")
            except Exception as e:
                st.error(f"调用失败: {e}")

# 提示用户配置 API Key
if not os.getenv("DEEPSEEK_API_KEY"):
    st.warning(
        "⚠️ 请在项目根目录创建 `.env` 文件并添加以下配置：\n\n"
        "DEEPSEEK_API_KEY=your_api_key_here\n"
        "DEEPSEEK_API_URL=https://api.deepseek.com/v1/chat/completions\n\n"
        "配置后重启服务生效"
    )

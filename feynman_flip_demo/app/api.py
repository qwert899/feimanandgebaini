from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import requests
import json
from dotenv import load_dotenv  # 添加环境变量加载

load_dotenv()  # 加载 .env 文件

app = FastAPI()

# 从环境变量中读取 DeepSeek API 配置
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_URL = os.getenv("DEEPSEEK_API_URL")

# 请求头
headers = {
    "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
    "Content-Type": "application/json",
}

class FeynmanRequest(BaseModel):
    topic: str
    user_explanation: str

class CopernicusRequest(BaseModel):
    topic: str 
    user_solution: str

class ResponseModel(BaseModel):
    response: str

@app.post("/feynman")
def feynman_learning(request: FeynmanRequest):
    if not DEEPSEEK_API_KEY or not DEEPSEEK_API_URL:
        raise HTTPException(status_code=500, detail="DeepSeek API 配置缺失")

    # 评估用户解释的提示词
    prompt = f"""
    请评估用户对'{request.topic}'的解释：
    {request.user_explanation}

    评估标准：
    1. 准确性(0-10分)
    2. 完整性(0-10分) 
    3. 简单易懂程度(0-10分)
    4. 改进建议(最多3条)
    """

    data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 1500
    }

    try:
        response = requests.post(DEEPSEEK_API_URL, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        return {"response": result["choices"][0]["message"]["content"].strip()}
    except Exception as e:
        # 避免暴露详细错误信息
        raise HTTPException(status_code=500, detail="DeepSeek API 调用失败")

@app.post("/copernicus")
def copernicus_flip(request: CopernicusRequest):
    if not DEEPSEEK_API_KEY or not DEEPSEEK_API_URL:
        raise HTTPException(status_code=500, detail="DeepSeek API 配置缺失")

    # 评估用户解决方案的提示词
    prompt = f"""
    请评估用户对'{request.topic}'的解决方案：
    {request.user_solution}

    评估标准：
    1. 创新性(0-10分)
    2. 可行性(0-10分)
    3. 全面性(0-10分)
    4. 改进建议(最多3条)
    """

    data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 1500
    }

    try:
        response = requests.post(DEEPSEEK_API_URL, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        return {"response": result["choices"][0]["message"]["content"].strip()}
    except Exception as e:
        # 避免暴露详细错误信息
        raise HTTPException(status_code=500, detail="DeepSeek API 调用失败")

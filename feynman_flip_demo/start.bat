@echo off
echo 正在启动学习助手...
echo 请确保已安装 Python 3.8+ 和依赖库（运行 pip install -r requirements.txt）

REM 检查 Python 是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未找到 Python，请安装 Python 3.8+
    pause
    exit /b 1
)

REM 激活虚拟环境（如果存在）
if exist "venv\Scripts\activate" (
    call venv\Scripts\activate
)

REM 启动后端服务
start "学习助手服务" cmd /k "uvicorn app.api:app --reload --port 8000 & cd app && streamlit run main.py"

REM 等待服务启动
timeout /t 5 >nul

echo 应用已启动！
echo 后端：http://localhost:8000
echo 前端：http://localhost:8501
echo 正在打开浏览器...
start http://localhost:8501

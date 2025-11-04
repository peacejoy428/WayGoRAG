@echo off
echo ====================================
echo  WayGo Backend Server Starting...
echo ====================================
echo.

REM 激活虚拟环境（如果有）
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
)

REM 启动Flask服务器
echo Starting Flask server...
python app.py

pause


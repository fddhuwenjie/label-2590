@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

:: 魔塔游戏启动脚本 (Windows)

echo [INFO] 魔塔游戏启动脚本
echo [INFO] ==================
echo.

:: 获取脚本所在目录
cd /d "%~dp0"

:: 检查Python版本是否满足要求 (>= 3.8)
set "PYTHON_CMD="
set "PYTHON_VERSION_OK=0"

:: 检测多个Python命令
call :check_python_version python
if "%PYTHON_VERSION_OK%"=="1" goto :python_ready

call :check_python_version python3
if "%PYTHON_VERSION_OK%"=="1" goto :python_ready

call :check_python_version py
if "%PYTHON_VERSION_OK%"=="1" goto :python_ready

:: 检测特定版本
call :check_python_version python3.12
if "%PYTHON_VERSION_OK%"=="1" goto :python_ready

call :check_python_version python3.11
if "%PYTHON_VERSION_OK%"=="1" goto :python_ready

call :check_python_version python3.10
if "%PYTHON_VERSION_OK%"=="1" goto :python_ready

call :check_python_version python3.9
if "%PYTHON_VERSION_OK%"=="1" goto :python_ready

call :check_python_version python3.8
if "%PYTHON_VERSION_OK%"=="1" goto :python_ready

:: 未找到合适的Python
echo [WARNING] 未检测到满足要求的 Python (需要 ^>= 3.8)
echo [INFO] 正在尝试安装 Python...

:: 尝试从 Microsoft Store 安装 Python
start ms-windows-store://search/?query=python

echo [ERROR] 请手动安装 Python 3.8 或更高版本
echo [INFO] 您可以从以下地址下载:
echo [INFO] https://www.python.org/downloads/
echo.
echo [INFO] 安装时请勾选 "Add Python to PATH"
echo.
pause
exit /b 1

:check_python_version
set "TEST_CMD=%~1"
%TEST_CMD% --version >nul 2>&1
if %errorlevel% neq 0 exit /b 1

:: 获取版本号
for /f "tokens=2" %%a in ('%TEST_CMD% --version 2^>^&1') do (
    set "PY_VERSION=%%a"
)

:: 解析版本号
for /f "tokens=1,2 delims=." %%a in ("%PY_VERSION%") do (
    set "PY_MAJOR=%%a"
    set "PY_MINOR=%%b"
)

:: 检查版本是否 >= 3.8
if %PY_MAJOR% gtr 3 (
    set "PYTHON_CMD=%TEST_CMD%"
    set "PYTHON_VERSION_OK=1"
    exit /b 0
)
if %PY_MAJOR% equ 3 (
    if %PY_MINOR% geq 8 (
        set "PYTHON_CMD=%TEST_CMD%"
        set "PYTHON_VERSION_OK=1"
        exit /b 0
    )
)
exit /b 1

:python_ready
echo [SUCCESS] Python 已安装: %PYTHON_CMD%

:: 显示 Python 版本
for /f "tokens=2" %%a in ('%PYTHON_CMD% --version 2^>^&1') do (
    echo [INFO] Python 版本: %%a
)

:: 检查 Tkinter
echo [INFO] 检查 Tkinter...
%PYTHON_CMD% -c "import tkinter" 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] 未检测到 Tkinter
    echo [INFO] 请重新安装 Python，并确保勾选 "tcl/tk and IDLE"
    pause
    exit /b 1
)
echo [SUCCESS] Tkinter 已安装

:: 检查并安装依赖
echo [INFO] 检查依赖...
if exist "Backend\requirements.txt" (
    echo [INFO] 安装依赖...
    
    :: 检测 pip
    set PIP_CMD=
    
    pip --version >nul 2>&1
    if %errorlevel% == 0 (
        set PIP_CMD=pip
    ) else (
        pip3 --version >nul 2>&1
        if %errorlevel% == 0 (
            set PIP_CMD=pip3
        )
    )
    
    if defined PIP_CMD (
        %PIP_CMD% install -r Backend\requirements.txt
        if %errorlevel% == 0 (
            echo [SUCCESS] 依赖安装完成
        ) else (
            echo [WARNING] 依赖安装可能失败，尝试继续...
        )
    ) else (
        echo [WARNING] 未检测到 pip，跳过依赖安装
    )
) else (
    echo [WARNING] 未找到 requirements.txt，跳过依赖安装
)

:: 启动游戏
echo.
echo [INFO] 启动魔塔游戏...
echo [INFO] ==================
echo.

%PYTHON_CMD% Frontend\main.py

echo.
echo [INFO] 游戏已退出
echo.
pause

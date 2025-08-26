@echo off
chcp 65001 >nul
echo ===============================
echo    Ollama 环境检查和安装脚本
echo ===============================
echo.

:: 检查Python是否安装
echo [1/4] 检查 Python 环境...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Python 已安装
    python --version
) else (
    echo ❌ Python 未安装，请先安装 Python 3.7+
    goto :end
)
echo.

:: 检查pip是否可用
echo [2/4] 检查 pip 包管理器...
pip --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ pip 可用
) else (
    echo ❌ pip 不可用
    goto :end
)
echo.

:: 安装requests库
echo [3/4] 安装 Python 依赖...
pip install requests
if %errorlevel% equ 0 (
    echo ✅ 依赖安装完成
) else (
    echo ❌ 依赖安装失败
)
echo.

:: 检查Ollama是否安装
echo [4/4] 检查 Ollama 安装状态...
ollama --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Ollama 已安装
    ollama --version
    echo.
    echo 🎉 所有环境就绪！你可以：
    echo 1. 运行: python ollama_example.py
    echo 2. 或者直接使用: ollama run qwen2.5:0.5b
) else (
    echo ❌ Ollama 未安装
    echo.
    echo 📋 请按以下步骤手动安装 Ollama：
    echo 1. 访问: https://ollama.com/download
    echo 2. 下载 Windows 版本安装程序
    echo 3. 运行安装程序
    echo 4. 重启终端
    echo 5. 再次运行此脚本检查
)

:end
echo.
echo 按任意键退出...
pause >nul
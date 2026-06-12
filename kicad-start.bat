@echo off
REM ============================================================
REM  电子工程师智能体 - KiCad 项目启动脚本
REM  用法: kicad-start.bat <项目名>
REM ============================================================

setlocal enabledelayedexpansion

if "%~1"=="" (
    echo 用法: %~nx0 ^<项目名^>
    echo 示例: %~nx0 my-pcb-design
    pause
    exit /b 1
)

set PROJECT_NAME=%~1
set WORKSPACE=%~dp0projects\%PROJECT_NAME%
set KICAD_DIR=F:\KiCad\10.0\bin
set KICAD_EXE=%KICAD_DIR%\kicad.exe

REM 验证 KiCad 安装
if not exist "%KICAD_EXE%" (
    echo [X] 错误: KiCad 未找到 - %KICAD_EXE%
    echo     请确认 KiCad 10.0 安装在 F:\KiCad\10.0
    pause
    exit /b 1
)

echo ========================================
echo   电路匠 ⚡ - KiCad 项目启动器
echo ========================================
echo.
echo 项目名称: %PROJECT_NAME%
echo 工作目录: %WORKSPACE%
echo KiCad路径: %KICAD_DIR%
echo.

REM 添加 KiCad 到 PATH（当前会话）
set PATH=%KICAD_DIR%;%PATH%

REM 创建项目目录结构
if not exist "%WORKSPACE%" (
    mkdir "%WORKSPACE%"
    mkdir "%WORKSPACE%\schematic"
    mkdir "%WORKSPACE%\pcb"
    mkdir "%WORKSPACE%\library"
    mkdir "%WORKSPACE%\output"
    mkdir "%WORKSPACE%\doc"
    echo [√] 项目目录已创建
) else (
    echo [!] 项目目录已存在，继续...
)

REM 启动 KiCad 并打开项目（如果已有项目文件）
if exist "%WORKSPACE%\%PROJECT_NAME%.kicad_pro" (
    echo [√] 打开现有项目...
    start "" "%KICAD_EXE%" "%WORKSPACE%\%PROJECT_NAME%.kicad_pro"
) else (
    echo [*] 启动 KiCad（新项目）...
    start "" "%KICAD_EXE%" "%WORKSPACE%"
)

echo.
echo KiCad 已启动！
echo 设计文件保存在: %WORKSPACE%
echo.
pause

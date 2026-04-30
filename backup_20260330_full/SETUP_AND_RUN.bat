@echo off
title Air Quality Monitor - Setup & Run
echo ========================================
echo   QUAN TRAC CHAT LUONG KHONG KHI
echo   Setup tu dong + Khoi dong
echo ========================================
echo.

REM Lay thu muc chua file bat nay
set "APPDIR=%~dp0"

REM Tao venv neu chua co
if not exist "%APPDIR%venv\Scripts\python.exe" (
    echo [1/3] Tao moi truong ao Python...
    python -m venv "%APPDIR%venv"
    if errorlevel 1 (
        echo [LOI] Khong tim thay Python. Hay cai Python 3.10+ truoc.
        pause
        exit /b 1
    )
) else (
    echo [1/3] Moi truong ao san co - bo qua.
)

REM Cai thu vien
echo [2/3] Cai dat thu vien can thiet...
"%APPDIR%venv\Scripts\pip.exe" install -r "%APPDIR%requirements.txt" --quiet
if errorlevel 1 (
    echo [LOI] Cai dat thu vien that bai.
    pause
    exit /b 1
)

REM Chay app
echo [3/3] Dang khoi dong ung dung...
echo.
echo (Nhan Ctrl+C de dung)
echo.
"%APPDIR%venv\Scripts\python.exe" "%APPDIR%air_quality_app.py"

if errorlevel 1 (
    echo.
    echo [LOI] Ung dung gap su co.
    pause
)

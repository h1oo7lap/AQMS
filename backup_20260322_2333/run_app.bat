@echo off
title Air Quality Monitor
echo ========================================
echo   QUAN TRAC CHAT LUONG KHONG KHI
echo ========================================
echo.
echo Dang khoi dong ung dung...
echo (Nhan Ctrl+C de dung)
echo.
"d:\GiaoDien\venv\Scripts\python.exe" "d:\GiaoDien\air_quality_app.py"
if errorlevel 1 (
    echo.
    echo [LOI] Ung dung gap su co. Kiem tra lai cai dat.
    pause
)

@echo off
title Frontend Server
color 0A

echo.
echo ============================================
echo    Starting Frontend Server
echo ============================================
echo.

cd /d "%~dp0"

if not exist "node_modules" (
    echo WARNING: Dependencies not installed!
    echo.
    echo Please run: npm install
    echo.
    pause
    exit /b 1
)

echo SUCCESS: Dependencies found
echo.
echo Starting development server...
echo.
echo Server will be at: http://localhost:5173
echo.
echo Keep this window open!
echo Press Ctrl+C to stop
echo.

npm run dev

pause

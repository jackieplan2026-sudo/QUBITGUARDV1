@echo off
REM QUBITGUARD - Start All Services
REM ©2025 QUBITGUARD. All Rights Reserved. Made With 💚 For The Discord Community

title QUBITGUARD - Starting All Services
color 0A

echo ========================================
echo    🛡️  QUBITGUARD STARTUP CONTROL
echo ========================================
echo.

REM Change to QUBITGUARD directory
cd /d "C:\Users\GamerJingles#5678757\QUBITGUARD"

echo [INFO] Starting QUBITGUARD Bot and Dashboard...
echo.

REM Check if virtual environment exists
if not exist ".venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found!
    echo Please run setup first.
    pause
    exit /b 1
)

echo [INFO] Activating virtual environment...
call .venv\Scripts\activate.bat

REM Start the bot in a new window
echo [INFO] Starting Discord Bot...
start "QUBITGUARD Bot" cmd /k "cd /d C:\Users\GamerJingles#5678757\QUBITGUARD && .venv\Scripts\activate.bat && python bot\bot.py"

REM Wait a few seconds
timeout /t 3 /nobreak > nul

REM Start the dashboard in a new window
echo [INFO] Starting Web Dashboard...
start "QUBITGUARD Dashboard" cmd /k "cd /d C:\Users\GamerJingles#5678757\QUBITGUARD\dashboard && npm run dev"

echo.
echo ========================================
echo ✅ QUBITGUARD Services Started!
echo.
echo Bot: Check the "QUBITGUARD Bot" window
echo Dashboard: http://localhost:3000
echo.
echo ℹ️  You can safely close this window
echo ========================================
echo.

pause

@echo off
REM QUBITGUARD - Restart All Services
REM ©2025 QUBITGUARD. All Rights Reserved. Made With 💚 For The Discord Community

title QUBITGUARD - Restarting All Services
color 0E

echo ========================================
echo    🔄 QUBITGUARD RESTART CONTROL
echo ========================================
echo.

REM Change to QUBITGUARD directory
cd /d "C:\Users\GamerJingles#5678757\QUBITGUARD"

echo [INFO] Stopping existing QUBITGUARD services...
echo.

REM Kill any existing Node.js processes (dashboard)
echo [INFO] Stopping dashboard processes...
taskkill /F /IM "node.exe" /T 2>nul
taskkill /F /IM "npm.exe" /T 2>nul

REM Kill any Python processes that might be running the bot
echo [INFO] Stopping bot processes...
for /f "tokens=2" %%a in ('tasklist /FI "IMAGENAME eq python.exe" /FO CSV ^| find "python.exe"') do (
    taskkill /F /PID %%a 2>nul
)

REM Wait for processes to terminate
timeout /t 3 /nobreak > nul

echo [INFO] Services stopped. Starting restart...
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
echo ✅ QUBITGUARD Services Restarted!
echo.
echo Bot: Check the "QUBITGUARD Bot" window
echo Dashboard: http://localhost:3000
echo.
echo ℹ️  You can safely close this window
echo ========================================
echo.

pause

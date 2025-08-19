#!/usr/bin/env python3
"""
QUBITGUARD - Start All Services (Python)
©2025 QUBITGUARD. All Rights Reserved. Made With 💚 For The Discord Community
"""

import os
import sys
import time
import subprocess
import platform
from pathlib import Path

# QUBITGUARD directory
QUBITGUARD_DIR = Path(__file__).parent.parent
BOT_DIR = QUBITGUARD_DIR / "bot"
DASHBOARD_DIR = QUBITGUARD_DIR / "dashboard"
VENV_DIR = QUBITGUARD_DIR / ".venv"

def print_header():
    """Print startup header"""
    print("=" * 50)
    print("    🛡️  QUBITGUARD STARTUP CONTROL")
    print("=" * 50)
    print()

def check_environment():
    """Check if required directories exist"""
    if not BOT_DIR.exists():
        print("❌ Error: Bot directory not found!")
        return False
    
    if not DASHBOARD_DIR.exists():
        print("❌ Error: Dashboard directory not found!")
        return False
    
    if not VENV_DIR.exists():
        print("❌ Error: Virtual environment not found!")
        print("Please run setup first.")
        return False
    
    return True

def start_bot():
    """Start the Discord bot"""
    print("🚀 Starting Discord Bot...")
    
    if platform.system() == "Windows":
        # Windows
        venv_python = VENV_DIR / "Scripts" / "python.exe"
        bot_script = BOT_DIR / "bot.py"
        
        cmd = [str(venv_python), str(bot_script)]
        
        # Start in new window
        subprocess.Popen(
            ['start', 'cmd', '/k'] + cmd,
            shell=True,
            cwd=str(QUBITGUARD_DIR)
        )
    else:
        # Linux/Mac
        venv_python = VENV_DIR / "bin" / "python"
        bot_script = BOT_DIR / "bot.py"
        
        subprocess.Popen(
            [str(venv_python), str(bot_script)],
            cwd=str(QUBITGUARD_DIR)
        )

def start_dashboard():
    """Start the web dashboard"""
    print("🌐 Starting Web Dashboard...")
    
    if platform.system() == "Windows":
        # Start in new window
        subprocess.Popen(
            ['start', 'cmd', '/k', 'npm', 'run', 'dev'],
            shell=True,
            cwd=str(DASHBOARD_DIR)
        )
    else:
        subprocess.Popen(
            ['npm', 'run', 'dev'],
            cwd=str(DASHBOARD_DIR)
        )

def main():
    """Main startup function"""
    print_header()
    
    if not check_environment():
        input("Press Enter to exit...")
        sys.exit(1)
    
    print("📋 Starting QUBITGUARD services...")
    print()
    
    # Start bot
    start_bot()
    time.sleep(2)
    
    # Start dashboard
    start_dashboard()
    time.sleep(2)
    
    print()
    print("=" * 50)
    print("✅ QUBITGUARD Services Started!")
    print()
    print("Bot: Check the bot console window")
    print("Dashboard: http://localhost:3000")
    print()
    print("ℹ️  You can safely close this window")
    print("=" * 50)
    print()
    
    input("Press Enter to exit...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Startup cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error during startup: {e}")
        input("Press Enter to exit...")
        sys.exit(1)

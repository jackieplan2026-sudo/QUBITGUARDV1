#!/usr/bin/env python3
"""
QUBITGUARD Command Sync Script
Forces synchronization of all slash commands with Discord

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import asyncio
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import discord
from discord.ext import commands

# Add bot directory to path for imports
sys.path.append(str(Path(__file__).parent / "bot"))
sys.path.append(str(Path(__file__).parent))

from main import QubitGuardBot

async def sync_commands():
    """Force sync all commands with Discord"""
    
    # Load environment variables
    load_dotenv()
    
    token = os.getenv('DISCORD_BOT_TOKEN')
    if not token:
        print("❌ DISCORD_BOT_TOKEN not found in environment variables!")
        return
    
    print("🚀 Starting QUBITGUARD command sync...")
    
    # Create bot instance
    bot = QubitGuardBot()
    
    try:
        # Start the bot
        async with bot:
            await bot.setup_hook()  # Load all cogs
            
            print("📡 Syncing commands globally...")
            synced = await bot.tree.sync()
            print(f"✅ Synced {len(synced)} commands globally")
            
            # Print all synced commands
            print("\n🎯 **Synced Commands:**")
            for cmd in synced:
                print(f"   /{cmd.name} - {cmd.description}")
            
            print(f"\n🎉 Command sync completed successfully!")
            print(f"📝 Commands should now appear in Discord within 1 hour globally")
            print(f"⚡ For instant testing, kick and re-add the bot to your server")
            
    except Exception as e:
        print(f"❌ Error during command sync: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    
    asyncio.run(sync_commands())

#!/usr/bin/env python3
"""
QUBITGUARD - Quantum-Grade Discord Security Bot
Optimized Launcher for Windows 10 Professional + Python 3.11

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import asyncio
import os
import sys
import logging
from datetime import datetime
import traceback

# Essential imports for Discord bot
import discord
from discord.ext import commands, tasks
from discord import app_commands

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('qubitguard.log', encoding='utf-8')
    ]
)

class QubitGuardBot(commands.Bot):
    """
    QUBITGUARD - Enterprise Discord Security Bot
    Optimized for Windows 10 Professional
    """
    
    def __init__(self):
        # Bot configuration (no privileged intents required)
        intents = discord.Intents.default()
        intents.guilds = True
        intents.guild_messages = True
        intents.guild_reactions = True
        # Privileged intents disabled for easier setup
        # intents.message_content = True  # Enable in Discord Developer Portal if needed
        # intents.members = True  # Enable in Discord Developer Portal if needed
        
        # Initialize bot
        super().__init__(
            command_prefix='/',
            intents=intents=True,
            application_id=int(os.getenv('DISCORD_CLIENT_ID', '1405964066626867261')),
            owner_id=int(os.getenv('BOT_OWNER_ID', '1105878515599036416')),
            help_command=True,
            case_insensitive=True
        )
        
        # Bot statistics
        self.startup_time = datetime.utcnow()
        self.command_count = 0
        
        print("🛡️ QUBITGUARD Bot initialized for Windows 10 Professional")
    
    async def setup_hook(self):
        """Setup hook when bot starts"""
        try:
            print("🔧 Setting up QUBITGUARD...")
            
            # Sync slash commands
            synced = await self.tree.sync()
            print(f"✅ Synced {len(synced)} slash commands")
            
            # Start status updater
            self.status_updater.start()
            
            print("✅ QUBITGUARD setup complete!")
            
        except Exception as e:
            print(f"❌ Setup failed: {e}")
            traceback.print_exc()
    
    async def on_ready(self):
        """Called when bot comes online"""
        print(f"""
╔══════════════════════════════════════════════════════════════╗
║                    QUBITGUARD IS ONLINE!                     ║
║             Protecting Communities with Quantum Precision    ║
╚══════════════════════════════════════════════════════════════╝

🤖 Bot: {self.user}
🌐 Servers: {len(self.guilds)}
👥 Users: {sum(g.member_count or 0 for g in self.guilds):,}
⚡ Python: {sys.version.split()[0]}
🖥️ OS: Windows 10 Professional
🛡️ Status: ONLINE & PROTECTING

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
""")
        
        # Set bot activity
        activity = discord.Activity(
            type=discord.ActivityType.watching,
            name="🛡️ Protecting Communities with Quantum Precision"
        )
        await self.change_presence(activity=activity, status=discord.Status.online)
    
    @tasks.loop(minutes=5)
    async def status_updater(self):
        """Update bot status periodically"""
        try:
            activities = [
                "🛡️ Quantum Security",
                f"🌐 {len(self.guilds)} Servers",
                f"👥 {sum(g.member_count or 0 for g in self.guilds):,} Users",
                "⚡ Enterprise Protection",
                "🔒 Advanced Moderation"
            ]
            
            activity_text = activities[int(datetime.utcnow().minute / 12) % len(activities)]
            activity = discord.Activity(
                type=discord.ActivityType.watching,
                name=activity_text
            )
            await self.change_presence(activity=activity)
            
        except Exception as e:
            print(f"Status update failed: {e}")
    
    # Developer Commands (Your Exclusive Access)
    @app_commands.command(name="dev_status", description="🔧 System status (Developer Only)")
    async def dev_status(self, interaction: discord.Interaction):
        """System status dashboard - Developer only"""
        if interaction.user.id != 1105878515599036416:
            await interaction.response.send_message("❌ This command is restricted to the bot developer.", ephemeral=True)
            return
        
        uptime = datetime.utcnow() - self.startup_time
        
        embed = discord.Embed(
            title="🛡️ QUBITGUARD System Status",
            description="**Enterprise Discord Security Suite**",
            color=0x00ff88,
            timestamp=datetime.utcnow()
        )
        
        embed.add_field(
            name="🤖 Bot Status",
            value=f"```yaml\nStatus: ONLINE\nLatency: {round(self.latency * 1000)}ms\nUptime: {uptime.days}d {uptime.seconds//3600}h {(uptime.seconds//60)%60}m```",
            inline=False
        )
        
        embed.add_field(
            name="📊 Statistics",
            value=f"```yaml\nServers: {len(self.guilds)}\nUsers: {sum(g.member_count or 0 for g in self.guilds):,}\nCommands: {self.command_count}```",
            inline=True
        )
        
        embed.add_field(
            name="🖥️ System",
            value=f"```yaml\nPython: {sys.version.split()[0]}\nOS: Windows 10 Pro\nDiscord.py: {discord.__version__}```",
            inline=True
        )
        
        embed.set_footer(text="©2025 QUBITGUARD • Quantum-Grade Security")
        
        await interaction.response.send_message(embed=embed, ephemeral=True)
        self.command_count += 1
    
    @app_commands.command(name="vote", description="🗳️ Vote for QUBITGUARD and get rewards!")
    async def vote(self, interaction: discord.Interaction):
        """Vote for the bot on top.gg"""
        embed = discord.Embed(
            title="🗳️ Vote for QUBITGUARD!",
            description=(
                "**Help us grow and get amazing rewards!**\n\n"
                "🎁 **Vote Rewards:**\n"
                "• **+100 XP Boost** for 24 hours\n"
                "• **+50 Quantum Coins**\n"
                "• **24h Premium Features**\n\n"
                "🌟 **Why Vote?**\n"
                "• Supports QUBITGUARD development\n"
                "• Helps other communities discover us\n"
                "• Shows your appreciation!\n"
            ),
            color=0x00ffff,
            timestamp=datetime.utcnow()
        )
        
        embed.add_field(
            name="🔗 Vote Here",
            value=f"**[🏆 Vote on Top.gg](https://top.gg/bot/1405964066626867261/vote)**\n"
                  f"**[🌟 Discord Bot List](https://discordbotlist.com/bots/qubitguard/upvote)**",
            inline=False
        )
        
        embed.set_footer(
            text="©2025 QUBITGUARD • Quantum-Grade Security",
            icon_url=self.user.avatar.url if self.user.avatar else None
        )
        
        # Vote buttons
        view = discord.ui.View()
        view.add_item(discord.ui.Button(
            label="🏆 Vote on Top.gg",
            url="https://top.gg/bot/1405964066626867261/vote",
            style=discord.ButtonStyle.link
        ))
        
        await interaction.response.send_message(embed=embed, view=view)
        self.command_count += 1
    
    @app_commands.command(name="lockdown", description="🚨 Emergency server lockdown")
    @app_commands.describe(reason="Reason for lockdown")
    async def lockdown(self, interaction: discord.Interaction, reason: str = "Emergency lockdown"):
        """Emergency server lockdown"""
        if not interaction.user.guild_permissions.administrator:
            await interaction.response.send_message("❌ Administrator permissions required.", ephemeral=True)
            return
        
        try:
            guild = interaction.guild
            locked_channels = []
            
            # Lock all text channels
            for channel in guild.text_channels:
                try:
                    overwrite = discord.PermissionOverwrite()
                    overwrite.send_messages = False
                    await channel.set_permissions(guild.default_role, overwrite=overwrite)
                    locked_channels.append(channel.name)
                except:
                    continue
            
            embed = discord.Embed(
                title="🚨 SERVER LOCKDOWN ACTIVATED",
                description=f"**Reason:** {reason}\n\n**Channels Locked:** {len(locked_channels)}\n\n*Only administrators can send messages during lockdown.*",
                color=0xff0000,
                timestamp=datetime.utcnow()
            )
            
            embed.set_footer(text="Use /unlock to remove lockdown")
            
            await interaction.response.send_message(embed=embed)
            self.command_count += 1
            
        except Exception as e:
            await interaction.response.send_message(f"❌ Lockdown failed: {str(e)}", ephemeral=True)
    
    @app_commands.command(name="unlock", description="🔓 Remove server lockdown")
    async def unlock(self, interaction: discord.Interaction):
        """Remove server lockdown"""
        if not interaction.user.guild_permissions.administrator:
            await interaction.response.send_message("❌ Administrator permissions required.", ephemeral=True)
            return
        
        try:
            guild = interaction.guild
            unlocked_channels = []
            
            # Unlock all text channels
            for channel in guild.text_channels:
                try:
                    await channel.set_permissions(guild.default_role, overwrite=None)
                    unlocked_channels.append(channel.name)
                except:
                    continue
            
            embed = discord.Embed(
                title="🔓 SERVER LOCKDOWN REMOVED",
                description=f"**Channels Unlocked:** {len(unlocked_channels)}\n\n*Normal server operations resumed.*",
                color=0x00ff88,
                timestamp=datetime.utcnow()
            )
            
            await interaction.response.send_message(embed=embed)
            self.command_count += 1
            
        except Exception as e:
            await interaction.response.send_message(f"❌ Unlock failed: {str(e)}", ephemeral=True)
    
    @app_commands.command(name="serverinfo", description="📊 Display server information")
    async def serverinfo(self, interaction: discord.Interaction):
        """Display detailed server information"""
        guild = interaction.guild
        
        embed = discord.Embed(
            title=f"📊 {guild.name}",
            color=0x00ffff,
            timestamp=datetime.utcnow()
        )
        
        embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
        
        embed.add_field(
            name="🆔 Server Info",
            value=f"**ID:** {guild.id}\n**Owner:** {guild.owner}\n**Created:** <t:{int(guild.created_at.timestamp())}:R>",
            inline=True
        )
        
        embed.add_field(
            name="📊 Statistics",
            value=f"**Members:** {guild.member_count:,}\n**Channels:** {len(guild.channels)}\n**Roles:** {len(guild.roles)}",
            inline=True
        )
        
        embed.add_field(
            name="🛡️ Security",
            value=f"**Verification:** {guild.verification_level}\n**Filter:** {guild.explicit_content_filter}\n**MFA:** {'Yes' if guild.mfa_level else 'No'}",
            inline=True
        )
        
        embed.set_footer(text="Protected by QUBITGUARD")
        
        await interaction.response.send_message(embed=embed)
        self.command_count += 1

# Main execution
async def main():
    """Main function to run the bot"""
    print("🚀 Starting QUBITGUARD on Windows 10 Professional...")
    
    # Get Discord bot token
    token = os.getenv('DISCORD_BOT_TOKEN')
    if not token:
        print("❌ DISCORD_BOT_TOKEN not found in .env file!")
        print("📋 Make sure your .env file contains:")
        print("   DISCORD_BOT_TOKEN=your_bot_token_here")
        return
    
    # Initialize and run bot
    bot = QubitGuardBot()
    
    try:
        await bot.start(token)
    except KeyboardInterrupt:
        print("\n🛑 Shutting down QUBITGUARD...")
    except Exception as e:
        print(f"❌ Bot error: {e}")
        traceback.print_exc()
    finally:
        await bot.close()

if __name__ == "__main__":
    # Windows compatibility
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    
    print(f"""
╔══════════════════════════════════════════════════════════════╗
║                QUBITGUARD - QUANTUM LAUNCHER                 ║
║              Optimized for Windows 10 Professional          ║
╚══════════════════════════════════════════════════════════════╝

🖥️  Windows 10 Professional
🐍 Python {sys.version.split()[0]}
🛡️  Enterprise Discord Security

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
""")
    
    # Run the bot
    asyncio.run(main())

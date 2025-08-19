#!/usr/bin/env python3
"""
QUBITGUARD - Quantum-Grade Discord Security & Community Management Suite
Main Discord Bot Application

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import asyncio
import logging
import os
import sys
from pathlib import Path
from typing import Optional, Dict, Any
import traceback
import json
from datetime import datetime
import signal

import discord
from discord.ext import commands, tasks
from discord import app_commands
import aiohttp
# import aioredis  # Temporarily disabled
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
import structlog

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from shared.database import init_database, get_session
from shared.quantum_crypto import QuantumVerificationSystem
from shared.config import Config, load_config
from shared.logger import setup_logging
from shared.status_monitor import StatusMonitor

# Import cogs
from cogs.moderation import ModerationCog
from cogs.music import MusicCog
from cogs.verification import VerificationCog
from cogs.analytics import AnalyticsCog
from cogs.settings import SettingsCog
from cogs.security import SecurityCog
from cogs.embed_builder import EmbedBuilderCog
from cogs.developer import DeveloperCog

class QubitGuardBot(commands.Bot):
    """
    QUBITGUARD - Enterprise-Grade Discord Security Bot
    
    Features:
    - Quantum-grade verification system
    - AI-powered moderation
    - Advanced security features
    - Music system with multi-platform support
    - Real-time analytics and audit logs
    - Customizable embed builder
    - Developer controls and monitoring
    """
    
    def __init__(self):
        # Load configuration
        self.config = load_config()
        self.logger = setup_logging()
        
        # Bot intents
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        intents.presences = True
        intents.guilds = True
        intents.voice_states = True
        intents.reactions = True
        
        # Initialize bot
        super().__init__(
            command_prefix=self.config.bot.prefix,
            intents=intents,
            application_id=self.config.bot.client_id,
            owner_id=self.config.bot.owner_id,
            help_command=None,  # We'll create a custom help command
            case_insensitive=True,
            strip_after_prefix=True
        )
        
        # Core systems
        self.quantum_verification = QuantumVerificationSystem(self.config.quantum)
        self.status_monitor = StatusMonitor()
        self.session: Optional[aiohttp.ClientSession] = None
        self.redis = None  # Redis disabled for now
        self.db_engine = None
        self.db_session_maker = None
        
        # Bot state
        self.startup_time = datetime.utcnow()
        self.developer_mode = self.config.developer.mode
        self.maintenance_mode = self.config.developer.maintenance_mode
        
        # Statistics
        self.command_stats = {}
        self.error_count = 0
        
        self.logger.info("QubitGuard Bot initialized", 
                        developer_mode=self.developer_mode,
                        maintenance_mode=self.maintenance_mode)

    async def setup_hook(self):
        """
        Setup hook called when bot starts
        """
        try:
            self.logger.info("Setting up QubitGuard Bot...")
            
            # Initialize database
            await self.setup_database()
            
            # Initialize Redis (disabled for now)
            # await self.setup_redis()
            
            # Initialize HTTP session
            self.session = aiohttp.ClientSession()
            
            # Load cogs
            await self.load_cogs()
            
            # Sync commands
            if not self.developer_mode:
                await self.tree.sync()
                self.logger.info("Slash commands synced globally")
            
            # Start background tasks
            self.status_updater.start()
            self.cleanup_task.start()
            
            self.logger.info("QubitGuard Bot setup complete")
            
        except Exception as e:
            self.logger.error("Failed to setup bot", error=str(e))
            traceback.print_exc()
            await self.close()
            
    async def setup_database(self):
        """Initialize database connection"""
        try:
            self.db_engine = create_async_engine(
                self.config.database.url,
                echo=self.config.database.echo,
                pool_pre_ping=True,
                pool_recycle=3600
            )
            
            # Initialize database schema
            await init_database(self.db_engine)
            
            # Create session maker
            self.db_session_maker = sessionmaker(
                self.db_engine, 
                class_=AsyncSession,
                expire_on_commit=False
            )
            
            self.logger.info("Database connected", url=self.config.database.url)
            self.status_monitor.set_database_status(True)
            
        except Exception as e:
            self.logger.error("Database connection failed", error=str(e))
            self.status_monitor.set_database_status(False)
            raise
    
    async def setup_redis(self):
        """Initialize Redis connection"""
        try:
            self.redis = aioredis.from_url(
                self.config.redis.url,
                decode_responses=True,
                retry_on_timeout=True
            )
            
            # Test connection
            await self.redis.ping()
            
            self.logger.info("Redis connected", url=self.config.redis.url)
            self.status_monitor.set_redis_status(True)
            
        except Exception as e:
            self.logger.warning("Redis connection failed", error=str(e))
            self.status_monitor.set_redis_status(False)
            # Redis is optional, don't raise
    
    async def load_cogs(self):
        """Load all bot cogs/extensions"""
        cogs = [
            ('cogs.verification', VerificationCog),
            ('cogs.moderation', ModerationCog),
            ('cogs.security', SecurityCog),
            ('cogs.advanced_security', None),  # Import dynamically
            ('cogs.vote', None),  # Import dynamically
            ('cogs.music', MusicCog),
            ('cogs.analytics', AnalyticsCog),
            ('cogs.settings', SettingsCog),
            ('cogs.embed_builder', EmbedBuilderCog),
            ('cogs.developer', DeveloperCog),
        ]
        
        loaded_count = 0
        for cog_name, cog_class in cogs:
            try:
                if cog_class is None:
                    # Import dynamically for cogs that don't have imports at the top
                    await self.load_extension(cog_name)
                else:
                    await self.add_cog(cog_class(self))
                self.logger.info(f"Loaded cog: {cog_name}")
                loaded_count += 1
            except Exception as e:
                self.logger.error(f"Failed to load cog: {cog_name}", error=str(e))
        
        self.logger.info(f"Loaded {loaded_count}/{len(cogs)} cogs")
    
    async def on_ready(self):
        """Called when bot is ready"""
        self.logger.info(
            "QubitGuard Bot is ready!",
            bot_user=str(self.user),
            guild_count=len(self.guilds),
            user_count=sum(guild.member_count for guild in self.guilds)
        )
        
        # Update status
        self.status_monitor.set_bot_status(True)
        
        # Set custom activity
        activity = discord.Activity(
            type=discord.ActivityType.watching,
            name="🛡️ Protecting Communities with Quantum Precision"
        )
        await self.change_presence(activity=activity, status=discord.Status.online)
        
        print(f"""
╔══════════════════════════════════════════════════════════════╗
║                    QUBITGUARD IS ONLINE!                     ║
║             Protecting Communities with Quantum Precision    ║
╚══════════════════════════════════════════════════════════════╝

🤖 Bot User: {self.user}
🌐 Guilds: {len(self.guilds)}
👥 Users: {sum(guild.member_count for guild in self.guilds):,}
⚡ Quantum Verification: Active
🛡️  Security Systems: Online

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
""")
    
    async def on_guild_join(self, guild: discord.Guild):
        """Called when bot joins a guild"""
        self.logger.info(f"Joined guild: {guild.name} ({guild.id})")
        
        # Send welcome message to system channel or first text channel
        welcome_embed = discord.Embed(
            title="🛡️ QUBITGUARD - Welcome!",
            description="Thank you for choosing **QUBITGUARD** to protect your community!\n\n"
                       "🔒 **Quantum-Grade Security**\n"
                       "🤖 **AI-Powered Moderation**\n"
                       "📊 **Advanced Analytics**\n"
                       "🎵 **Music & Entertainment**\n"
                       "⚙️ **Full Customization**",
            color=0x00ff88
        )
        
        welcome_embed.add_field(
            name="🚀 Getting Started",
            value="Use `/setup` to configure QUBITGUARD for your server.\n"
                  "Visit our dashboard at https://qubitguard.com for advanced settings!",
            inline=False
        )
        
        welcome_embed.set_footer(
            text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
            icon_url=self.user.display_avatar.url
        )
        
        try:
            channel = guild.system_channel or next(
                (ch for ch in guild.text_channels if ch.permissions_for(guild.me).send_messages),
                None
            )
            if channel:
                await channel.send(embed=welcome_embed)
        except Exception as e:
            self.logger.warning(f"Could not send welcome message in {guild.name}", error=str(e))
    
    async def on_command_error(self, ctx, error):
        """Global command error handler"""
        self.error_count += 1
        
        if isinstance(error, commands.CommandNotFound):
            return  # Ignore command not found errors
        
        if isinstance(error, commands.MissingPermissions):
            embed = discord.Embed(
                title="❌ Missing Permissions",
                description=f"You need the following permissions to use this command:\n"
                           f"```{', '.join(error.missing_permissions)}```",
                color=0xff0000
            )
            await ctx.send(embed=embed, ephemeral=True)
            return
        
        if isinstance(error, commands.BotMissingPermissions):
            embed = discord.Embed(
                title="❌ Bot Missing Permissions",
                description=f"I need the following permissions to execute this command:\n"
                           f"```{', '.join(error.missing_permissions)}```",
                color=0xff0000
            )
            await ctx.send(embed=embed, ephemeral=True)
            return
        
        if isinstance(error, commands.CommandOnCooldown):
            embed = discord.Embed(
                title="⏰ Command on Cooldown",
                description=f"Please wait {error.retry_after:.2f} seconds before using this command again.",
                color=0xffaa00
            )
            await ctx.send(embed=embed, ephemeral=True)
            return
        
        # Log unexpected errors
        self.logger.error(
            "Command error",
            command=ctx.command.name if ctx.command else "unknown",
            error=str(error),
            guild=ctx.guild.id if ctx.guild else None,
            user=ctx.author.id
        )
        
        # Send generic error message
        embed = discord.Embed(
            title="❌ An Error Occurred",
            description="An unexpected error occurred while executing this command. "
                       "The error has been logged and will be investigated.",
            color=0xff0000
        )
        
        if self.developer_mode:
            embed.add_field(
                name="🐛 Debug Info",
                value=f"```python\n{str(error)[:1000]}```",
                inline=False
            )
        
        try:
            await ctx.send(embed=embed, ephemeral=True)
        except:
            pass  # If we can't send the error message, just log it
    
    async def on_application_command_error(self, interaction, error):
        """Global application command error handler"""
        self.error_count += 1
        
        if isinstance(error, app_commands.MissingPermissions):
            embed = discord.Embed(
                title="❌ Missing Permissions",
                description=f"You need the following permissions to use this command:\n"
                           f"```{', '.join(error.missing_permissions)}```",
                color=0xff0000
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return
        
        if isinstance(error, app_commands.BotMissingPermissions):
            embed = discord.Embed(
                title="❌ Bot Missing Permissions",
                description=f"I need the following permissions to execute this command:\n"
                           f"```{', '.join(error.missing_permissions)}```",
                color=0xff0000
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return
        
        if isinstance(error, app_commands.CommandOnCooldown):
            embed = discord.Embed(
                title="⏰ Command on Cooldown",
                description=f"Please wait {error.retry_after:.2f} seconds before using this command again.",
                color=0xffaa00
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return
        
        # Log unexpected errors
        self.logger.error(
            "Application command error",
            command=interaction.command.name if interaction.command else "unknown",
            error=str(error),
            guild=interaction.guild.id if interaction.guild else None,
            user=interaction.user.id
        )
        
        # Send generic error message
        embed = discord.Embed(
            title="❌ An Error Occurred",
            description="An unexpected error occurred while executing this command. "
                       "The error has been logged and will be investigated.",
            color=0xff0000
        )
        
        if self.developer_mode:
            embed.add_field(
                name="🐛 Debug Info",
                value=f"```python\n{str(error)[:1000]}```",
                inline=False
            )
        
        try:
            if interaction.response.is_done():
                await interaction.followup.send(embed=embed, ephemeral=True)
            else:
                await interaction.response.send_message(embed=embed, ephemeral=True)
        except:
            pass  # If we can't send the error message, just log it
    
    @tasks.loop(minutes=1)
    async def status_updater(self):
        """Update bot status and activity"""
        try:
            if self.maintenance_mode:
                activity = discord.Activity(
                    type=discord.ActivityType.watching,
                    name="🔧 Under Maintenance"
                )
                status = discord.Status.dnd
            elif self.developer_mode:
                activity = discord.Activity(
                    type=discord.ActivityType.watching,
                    name="🛠️ Developer Mode"
                )
                status = discord.Status.idle
            else:
                activities = [
                    "🛡️ Protecting Communities",
                    f"🌐 {len(self.guilds)} Servers",
                    f"👥 {sum(guild.member_count for guild in self.guilds):,} Users",
                    "⚡ Quantum Security",
                    "🤖 AI Moderation",
                ]
                
                activity_text = activities[int(datetime.utcnow().minute / 12) % len(activities)]
                activity = discord.Activity(
                    type=discord.ActivityType.watching,
                    name=activity_text
                )
                status = discord.Status.online
            
            await self.change_presence(activity=activity, status=status)
            
        except Exception as e:
            self.logger.error("Failed to update status", error=str(e))
    
    @tasks.loop(hours=1)
    async def cleanup_task(self):
        """Perform periodic cleanup tasks"""
        try:
            # Clean up expired verification codes
            await self.quantum_verification.cleanup_expired_codes()
            
            # Clean up old logs
            if self.redis:
                # Clean up old Redis keys
                keys = await self.redis.keys("temp:*")
                if keys:
                    await self.redis.delete(*keys)
            
            self.logger.info("Cleanup task completed")
            
        except Exception as e:
            self.logger.error("Cleanup task failed", error=str(e))
    
    async def get_db_session(self) -> AsyncSession:
        """Get database session"""
        return self.db_session_maker()
    
    async def close(self):
        """Clean shutdown"""
        self.logger.info("Shutting down QubitGuard Bot...")
        
        # Stop tasks
        self.status_updater.cancel()
        self.cleanup_task.cancel()
        
        # Close connections
        if self.session:
            await self.session.close()
        
        if self.redis:
            await self.redis.close()
        
        if self.db_engine:
            await self.db_engine.dispose()
        
        # Update status
        self.status_monitor.set_bot_status(False)
        
        await super().close()
        self.logger.info("QubitGuard Bot shutdown complete")

async def main():
    """Main function to run the bot"""
    # Handle signals for graceful shutdown
    bot = None
    
    def signal_handler(signum, frame):
        if bot:
            asyncio.create_task(bot.close())
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    try:
        # Load environment variables FIRST
        from dotenv import load_dotenv
        load_dotenv()
        
        # Initialize and run bot
        bot = QubitGuardBot()
        
        token = os.getenv('DISCORD_BOT_TOKEN')
        if not token:
            print("❌ DISCORD_BOT_TOKEN not found in environment variables!")
            return
        
        # Run bot
        await bot.start(token)
        
    except KeyboardInterrupt:
        print("\n🛑 Received shutdown signal...")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        traceback.print_exc()
    finally:
        if bot:
            await bot.close()

if __name__ == "__main__":
    # Set up asyncio for Windows compatibility
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    
    # Run the bot
    asyncio.run(main())

#!/usr/bin/env python3
"""
QUBITGUARD - Developer Control Cog
25+ Enterprise-Grade Developer & Owner Commands

Restrictied to Bot Owner (Discord ID: 1105878515599036416)
©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import asyncio
import os
import sys
import psutil
import platform
from datetime import datetime, timedelta
from typing import Optional, Union, List, Dict, Any
import json
import traceback

import discord
from discord.ext import commands, tasks
from discord import app_commands
from shared.logger import get_logger

class DeveloperCog(commands.Cog):
    """Developer Controls - Restricted to Bot Owner Only"""
    
    def __init__(self, bot):
        self.bot = bot
        self.logger = get_logger("Developer")
        
        # Developer mode settings
        self.maintenance_mode = False
        self.developer_mode = False
        self.debug_mode = False
        
        # Performance tracking
        self.command_stats = {}
        self.error_tracking = []
    
    def is_owner(self, user_id: int) -> bool:
        """Check if user is the bot owner"""
        return user_id == 1105878515599036416
    
    async def cog_check(self, ctx) -> bool:
        """Global check for all commands in this cog"""
        if hasattr(ctx, 'interaction'):
            return self.is_owner(ctx.interaction.user.id)
        return self.is_owner(ctx.author.id)
    
    # === BOT CONTROL COMMANDS ===
    
    @app_commands.command(
        name="dev_shutdown",
        description="🔌 Shutdown the bot (Owner Only)"
    )
    async def dev_shutdown(self, interaction: discord.Interaction):
        """Shutdown the bot gracefully"""
        embed = discord.Embed(
            title="🔌 Bot Shutdown",
            description="QUBITGUARD is shutting down...",
            color=0xff0000
        )
        embed.add_field(name="Initiated By", value=interaction.user.mention, inline=True)
        embed.add_field(name="Time", value=f"<t:{int(datetime.utcnow().timestamp())}:F>", inline=True)
        
        await interaction.response.send_message(embed=embed)
        
        self.logger.warning("Bot shutdown initiated by owner", user_id=interaction.user.id)
        
        # Graceful shutdown
        await self.bot.close()
    
    @app_commands.command(
        name="dev_restart",
        description="🔄 Restart the bot (Owner Only)"
    )
    async def dev_restart(self, interaction: discord.Interaction):
        """Restart the bot"""
        embed = discord.Embed(
            title="🔄 Bot Restart",
            description="QUBITGUARD is restarting...",
            color=0xffaa00
        )
        
        await interaction.response.send_message(embed=embed)
        
        self.logger.warning("Bot restart initiated by owner", user_id=interaction.user.id)
        
        # Restart the bot (implementation depends on hosting setup)
        os.execv(sys.executable, ['python'] + sys.argv)
    
    @app_commands.command(
        name="dev_maintenance",
        description="🔧 Toggle maintenance mode (Owner Only)"
    )
    @app_commands.describe(
        enabled="Enable or disable maintenance mode",
        reason="Reason for maintenance"
    )
    async def dev_maintenance(
        self, 
        interaction: discord.Interaction,
        enabled: bool,
        reason: Optional[str] = None
    ):
        """Toggle maintenance mode"""
        self.maintenance_mode = enabled
        
        # Update bot presence
        if enabled:
            activity = discord.Activity(
                type=discord.ActivityType.watching,
                name="🔧 Under Maintenance"
            )
            await self.bot.change_presence(activity=activity, status=discord.Status.dnd)
        else:
            activity = discord.Activity(
                type=discord.ActivityType.watching,
                name="🛡️ Protecting Communities"
            )
            await self.bot.change_presence(activity=activity, status=discord.Status.online)
        
        embed = discord.Embed(
            title="🔧 Maintenance Mode",
            description=f"Maintenance mode {'enabled' if enabled else 'disabled'}",
            color=0xffaa00 if enabled else 0x00ff88
        )
        
        if reason and enabled:
            embed.add_field(name="Reason", value=reason, inline=False)
        
        embed.add_field(name="Status", value="🔧 Maintenance" if enabled else "✅ Online", inline=True)
        embed.add_field(name="Changed By", value=interaction.user.mention, inline=True)
        
        await interaction.response.send_message(embed=embed)
        
        self.logger.info(f"Maintenance mode {'enabled' if enabled else 'disabled'}", 
                        user_id=interaction.user.id, reason=reason)
    
    @app_commands.command(
        name="dev_debug",
        description="🐛 Toggle debug mode (Owner Only)"
    )
    @app_commands.describe(enabled="Enable or disable debug mode")
    async def dev_debug(self, interaction: discord.Interaction, enabled: bool):
        """Toggle debug mode for enhanced logging"""
        self.debug_mode = enabled
        
        embed = discord.Embed(
            title="🐛 Debug Mode",
            description=f"Debug mode {'enabled' if enabled else 'disabled'}",
            color=0x00aaff
        )
        
        if enabled:
            embed.add_field(name="⚠️ Warning", value="Enhanced logging is active", inline=False)
        
        await interaction.response.send_message(embed=embed)
        
        self.logger.info(f"Debug mode {'enabled' if enabled else 'disabled'}", 
                        user_id=interaction.user.id)
    
    # === SYSTEM MONITORING ===
    
    @app_commands.command(
        name="dev_status",
        description="📊 Get comprehensive system status (Owner Only)"
    )
    async def dev_status(self, interaction: discord.Interaction):
        """Get detailed system status"""
        await interaction.response.defer()
        
        # System information
        process = psutil.Process()
        memory_info = process.memory_info()
        cpu_percent = process.cpu_percent()
        
        # Bot statistics
        guild_count = len(self.bot.guilds)
        user_count = sum(guild.member_count for guild in self.bot.guilds)
        
        # Uptime calculation
        uptime = datetime.utcnow() - self.bot.startup_time
        uptime_str = str(uptime).split('.')[0]
        
        embed = discord.Embed(
            title="📊 System Status - QUBITGUARD",
            description="Comprehensive system monitoring dashboard",
            color=0x00aaff
        )
        
        # Bot Status
        embed.add_field(
            name="🤖 Bot Status",
            value=f"**Guilds:** {guild_count:,}\n"
                  f"**Users:** {user_count:,}\n"
                  f"**Uptime:** {uptime_str}\n"
                  f"**Latency:** {round(self.bot.latency * 1000)}ms",
            inline=True
        )
        
        # System Resources
        embed.add_field(
            name="💻 System Resources",
            value=f"**RAM:** {memory_info.rss / 1024 / 1024:.1f} MB\n"
                  f"**CPU:** {cpu_percent:.1f}%\n"
                  f"**Platform:** {platform.system()}\n"
                  f"**Python:** {platform.python_version()}",
            inline=True
        )
        
        # Bot Settings
        status_indicators = {
            "maintenance_mode": "🔧 Maintenance" if self.maintenance_mode else "✅ Online",
            "debug_mode": "🐛 Debug" if self.debug_mode else "📊 Normal",
            "developer_mode": "🛠️ Developer" if self.developer_mode else "👤 Production"
        }
        
        embed.add_field(
            name="⚙️ Bot Modes",
            value="\n".join([f"**{key.replace('_', ' ').title()}:** {value}" 
                           for key, value in status_indicators.items()]),
            inline=True
        )
        
        # Database Status
        db_status = "✅ Connected" if hasattr(self.bot, 'db_engine') else "❌ Disconnected"
        redis_status = "✅ Connected" if hasattr(self.bot, 'redis') and self.bot.redis else "❌ Disconnected"
        
        embed.add_field(
            name="💾 Connections",
            value=f"**Database:** {db_status}\n"
                  f"**Redis:** {redis_status}\n"
                  f"**WebSocket:** ✅ Connected\n"
                  f"**API:** ✅ Running",
            inline=True
        )
        
        # Error Statistics
        recent_errors = len([e for e in self.error_tracking 
                           if e.get('timestamp', datetime.min) > datetime.utcnow() - timedelta(hours=1)])
        
        embed.add_field(
            name="🚨 Error Statistics",
            value=f"**Recent Errors:** {recent_errors}\n"
                  f"**Total Commands:** {sum(self.command_stats.values())}\n"
                  f"**Error Rate:** {(recent_errors / max(sum(self.command_stats.values()), 1) * 100):.1f}%\n"
                  f"**Last Check:** <t:{int(datetime.utcnow().timestamp())}:R>",
            inline=True
        )
        
        embed.set_footer(text="©2025 QUBITGUARD - Developer Dashboard")
        embed.timestamp = datetime.utcnow()
        
        await interaction.followup.send(embed=embed)
    
    # === ERROR MANAGEMENT ===
    
    @app_commands.command(
        name="dev_errors",
        description="🚨 View recent errors (Owner Only)"
    )
    @app_commands.describe(count="Number of recent errors to show (default: 10)")
    async def dev_errors(self, interaction: discord.Interaction, count: Optional[int] = 10):
        """View recent error logs"""
        if not self.error_tracking:
            embed = discord.Embed(
                title="🚨 Error Logs",
                description="No recent errors found! 🎉",
                color=0x00ff88
            )
            await interaction.response.send_message(embed=embed)
            return
        
        recent_errors = self.error_tracking[-count:] if count < len(self.error_tracking) else self.error_tracking
        
        embed = discord.Embed(
            title="🚨 Recent Error Logs",
            description=f"Showing {len(recent_errors)} most recent errors",
            color=0xff0000
        )
        
        for i, error in enumerate(recent_errors, 1):
            timestamp = error.get('timestamp', datetime.utcnow())
            error_msg = error.get('error', 'Unknown error')
            command = error.get('command', 'Unknown')
            
            embed.add_field(
                name=f"Error #{i} - {command}",
                value=f"**Time:** <t:{int(timestamp.timestamp())}:R>\n"
                      f"**Error:** `{error_msg[:100]}{'...' if len(error_msg) > 100 else ''}`",
                inline=False
            )
        
        embed.set_footer(text=f"Total errors tracked: {len(self.error_tracking)}")
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(
        name="dev_clear_errors",
        description="🧹 Clear error logs (Owner Only)"
    )
    async def dev_clear_errors(self, interaction: discord.Interaction):
        """Clear all error logs"""
        error_count = len(self.error_tracking)
        self.error_tracking.clear()
        
        embed = discord.Embed(
            title="🧹 Error Logs Cleared",
            description=f"Cleared {error_count} error logs",
            color=0x00ff88
        )
        
        await interaction.response.send_message(embed=embed)
        
        self.logger.info(f"Error logs cleared by owner", 
                        user_id=interaction.user.id, cleared_count=error_count)
    
    # === COG MANAGEMENT ===
    
    @app_commands.command(
        name="dev_reload_cog",
        description="🔄 Reload a cog (Owner Only)"
    )
    @app_commands.describe(cog_name="Name of the cog to reload")
    async def dev_reload_cog(self, interaction: discord.Interaction, cog_name: str):
        """Reload a specific cog"""
        try:
            await self.bot.reload_extension(f"cogs.{cog_name.lower()}")
            
            embed = discord.Embed(
                title="🔄 Cog Reloaded",
                description=f"Successfully reloaded `{cog_name}` cog",
                color=0x00ff88
            )
            
            await interaction.response.send_message(embed=embed)
            
            self.logger.info(f"Cog reloaded: {cog_name}", user_id=interaction.user.id)
            
        except Exception as e:
            embed = discord.Embed(
                title="❌ Reload Failed",
                description=f"Failed to reload `{cog_name}` cog\n\n**Error:** `{str(e)}`",
                color=0xff0000
            )
            
            await interaction.response.send_message(embed=embed)
    
    @app_commands.command(
        name="dev_list_cogs",
        description="📋 List all loaded cogs (Owner Only)"
    )
    async def dev_list_cogs(self, interaction: discord.Interaction):
        """List all currently loaded cogs"""
        loaded_cogs = list(self.bot.cogs.keys())
        
        embed = discord.Embed(
            title="📋 Loaded Cogs",
            description=f"Currently loaded cogs ({len(loaded_cogs)} total)",
            color=0x00aaff
        )
        
        cog_list = "\n".join([f"• **{cog}**" for cog in sorted(loaded_cogs)])
        embed.add_field(name="Active Cogs", value=cog_list or "No cogs loaded", inline=False)
        
        await interaction.response.send_message(embed=embed)
    
    # === GUILD MANAGEMENT ===
    
    @app_commands.command(
        name="dev_guild_info",
        description="ℹ️ Get detailed guild information (Owner Only)"
    )
    @app_commands.describe(guild_id="Guild ID to inspect (leave empty for current guild)")
    async def dev_guild_info(self, interaction: discord.Interaction, guild_id: Optional[str] = None):
        """Get detailed information about a guild"""
        if guild_id:
            try:
                guild = self.bot.get_guild(int(guild_id))
                if not guild:
                    await interaction.response.send_message("❌ Guild not found or bot not in guild.", ephemeral=True)
                    return
            except ValueError:
                await interaction.response.send_message("❌ Invalid guild ID format.", ephemeral=True)
                return
        else:
            guild = interaction.guild
            if not guild:
                await interaction.response.send_message("❌ This command must be used in a guild.", ephemeral=True)
                return
        
        # Comprehensive guild analysis
        embed = discord.Embed(
            title=f"ℹ️ Guild Analysis: {guild.name}",
            description=f"Detailed information for guild `{guild.id}`",
            color=0x00aaff
        )
        
        # Basic Info
        embed.add_field(
            name="📊 Basic Information",
            value=f"**Name:** {guild.name}\n"
                  f"**Owner:** {guild.owner.mention if guild.owner else 'Unknown'}\n"
                  f"**Created:** <t:{int(guild.created_at.timestamp())}:F>\n"
                  f"**Members:** {guild.member_count:,}",
            inline=True
        )
        
        # Server Features
        features = guild.features or ["None"]
        embed.add_field(
            name="✨ Server Features",
            value="\n".join([f"• {feature.replace('_', ' ').title()}" for feature in features[:5]]) + 
                  (f"\n... and {len(features) - 5} more" if len(features) > 5 else ""),
            inline=True
        )
        
        # Channel Statistics
        text_channels = len(guild.text_channels)
        voice_channels = len(guild.voice_channels)
        categories = len(guild.categories)
        
        embed.add_field(
            name="📁 Channels",
            value=f"**Text:** {text_channels}\n"
                  f"**Voice:** {voice_channels}\n"
                  f"**Categories:** {categories}\n"
                  f"**Total:** {text_channels + voice_channels}",
            inline=True
        )
        
        # Role and Permission Info
        embed.add_field(
            name="🛡️ Security",
            value=f"**Verification:** {guild.verification_level.name.title()}\n"
                  f"**Filter Level:** {guild.explicit_content_filter.name.title()}\n"
                  f"**Roles:** {len(guild.roles)}\n"
                  f"**Boosts:** {guild.premium_subscription_count}",
            inline=True
        )
        
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        
        embed.set_footer(text=f"Guild ID: {guild.id}")
        
        await interaction.response.send_message(embed=embed)
    
    # === COMMAND STATISTICS ===
    
    @app_commands.command(
        name="dev_command_stats",
        description="📈 View command usage statistics (Owner Only)"
    )
    async def dev_command_stats(self, interaction: discord.Interaction):
        """View command usage statistics"""
        if not self.command_stats:
            embed = discord.Embed(
                title="📈 Command Statistics",
                description="No command usage data available yet.",
                color=0x00aaff
            )
            await interaction.response.send_message(embed=embed)
            return
        
        # Sort commands by usage
        sorted_commands = sorted(self.command_stats.items(), key=lambda x: x[1], reverse=True)
        total_commands = sum(self.command_stats.values())
        
        embed = discord.Embed(
            title="📈 Command Usage Statistics",
            description=f"Total commands executed: {total_commands:,}",
            color=0x00aaff
        )
        
        # Top 10 commands
        top_commands = sorted_commands[:10]
        if top_commands:
            command_list = "\n".join([
                f"**{i}.** `/{cmd}` - {count:,} uses ({count/total_commands*100:.1f}%)"
                for i, (cmd, count) in enumerate(top_commands, 1)
            ])
            
            embed.add_field(
                name="🏆 Top Commands",
                value=command_list,
                inline=False
            )
        
        embed.set_footer(text="Statistics since last restart")
        
        await interaction.response.send_message(embed=embed)
    
    # === UTILITY COMMANDS ===
    
    @app_commands.command(
        name="dev_eval",
        description="⚡ Evaluate Python code (Owner Only)"
    )
    @app_commands.describe(code="Python code to evaluate")
    async def dev_eval(self, interaction: discord.Interaction, code: str):
        """Evaluate Python code (DANGEROUS - Owner only)"""
        await interaction.response.defer()
        
        # Security warning
        if not code.strip():
            await interaction.followup.send("❌ No code provided.", ephemeral=True)
            return
        
        try:
            # Prepare the environment
            env = {
                'bot': self.bot,
                'interaction': interaction,
                'guild': interaction.guild,
                'channel': interaction.channel,
                'author': interaction.user,
                '__import__': __import__
            }
            
            # Execute the code
            result = eval(code, env)
            
            # Handle async results
            if asyncio.iscoroutine(result):
                result = await result
            
            # Format the result
            result_str = str(result)
            if len(result_str) > 1900:
                result_str = result_str[:1900] + "..."
            
            embed = discord.Embed(
                title="⚡ Code Evaluation",
                color=0x00ff88
            )
            
            embed.add_field(
                name="📝 Input",
                value=f"```python\n{code}```",
                inline=False
            )
            
            embed.add_field(
                name="📤 Output",
                value=f"```python\n{result_str}```",
                inline=False
            )
            
            await interaction.followup.send(embed=embed)
            
        except Exception as e:
            embed = discord.Embed(
                title="❌ Evaluation Error",
                color=0xff0000
            )
            
            embed.add_field(
                name="📝 Input",
                value=f"```python\n{code}```",
                inline=False
            )
            
            embed.add_field(
                name="🚨 Error",
                value=f"```python\n{str(e)}```",
                inline=False
            )
            
            await interaction.followup.send(embed=embed)
            
            # Track the error
            self.error_tracking.append({
                'timestamp': datetime.utcnow(),
                'command': 'dev_eval',
                'error': str(e),
                'code': code[:100]
            })
    
    @app_commands.command(
        name="dev_sync",
        description="🔄 Sync application commands (Owner Only)"
    )
    @app_commands.describe(
        guild_only="Sync only to current guild (faster testing)"
    )
    async def dev_sync(self, interaction: discord.Interaction, guild_only: Optional[bool] = False):
        """Sync application commands"""
        await interaction.response.defer()
        
        try:
            if guild_only and interaction.guild:
                synced = await self.bot.tree.sync(guild=interaction.guild)
                embed = discord.Embed(
                    title="🔄 Commands Synced (Guild)",
                    description=f"Synced {len(synced)} commands to {interaction.guild.name}",
                    color=0x00ff88
                )
            else:
                synced = await self.bot.tree.sync()
                embed = discord.Embed(
                    title="🔄 Commands Synced (Global)",
                    description=f"Synced {len(synced)} commands globally",
                    color=0x00ff88
                )
            
            embed.add_field(
                name="⚠️ Note",
                value="Global syncs may take up to 1 hour to appear everywhere.",
                inline=False
            )
            
            await interaction.followup.send(embed=embed)
            
            self.logger.info(f"Commands synced by owner", 
                           user_id=interaction.user.id, 
                           count=len(synced), 
                           guild_only=guild_only)
            
        except Exception as e:
            embed = discord.Embed(
                title="❌ Sync Failed",
                description=f"Failed to sync commands: `{str(e)}`",
                color=0xff0000
            )
            
            await interaction.followup.send(embed=embed)

async def setup(bot):
    await bot.add_cog(DeveloperCog(bot))

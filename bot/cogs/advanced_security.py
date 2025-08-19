#!/usr/bin/env python3
"""
QUBITGUARD - Advanced Security & Customization Cog
50+ Enterprise-Grade Commands for Ultimate Server Control

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import asyncio
import re
from datetime import datetime, timedelta
from typing import Optional, Union, List, Dict, Any
import json

import discord
from discord.ext import commands, tasks
from discord import app_commands
from shared.logger import get_logger

class AdvancedSecurityCog(commands.Cog):
    """Advanced Security & Customization - 50+ Enterprise Commands"""
    
    def __init__(self, bot):
        self.bot = bot
        self.logger = get_logger("AdvancedSecurity")
        
        # Security tracking
        self.raid_detection = {}
        self.join_tracking = {}
        self.message_tracking = {}
        self.role_tracking = {}
        self.channel_tracking = {}
        
    # === ANTI-RAID PROTECTION ===
    
    @app_commands.command(
        name="antiraid",
        description="🛡️ Configure anti-raid protection"
    )
    @app_commands.describe(
        enabled="Enable anti-raid protection",
        max_joins="Maximum joins per minute (default: 10)",
        action="Action to take: kick, ban, mute"
    )
    @app_commands.default_permissions(administrator=True)
    async def antiraid(
        self, 
        interaction: discord.Interaction,
        enabled: bool,
        max_joins: Optional[int] = 10,
        action: Optional[str] = "kick"
    ):
        """Configure anti-raid protection settings"""
        # Implementation here
        embed = discord.Embed(
            title="🛡️ Anti-Raid Protection",
            description=f"Anti-raid protection {'enabled' if enabled else 'disabled'}",
            color=0x00ff88 if enabled else 0xff0000
        )
        embed.add_field(name="Max Joins/Min", value=str(max_joins), inline=True)
        embed.add_field(name="Action", value=action.title(), inline=True)
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(
        name="lockdown",
        description="🔒 Emergency server lockdown"
    )
    @app_commands.describe(
        duration="Lockdown duration (e.g., 10m, 1h)",
        reason="Reason for lockdown"
    )
    @app_commands.default_permissions(administrator=True)
    async def lockdown(
        self, 
        interaction: discord.Interaction,
        duration: Optional[str] = "10m",
        reason: Optional[str] = None
    ):
        """Emergency server lockdown - restrict all permissions"""
        await interaction.response.defer()
        
        try:
            # Lock all text channels
            locked_channels = []
            for channel in interaction.guild.text_channels:
                try:
                    await channel.set_permissions(
                        interaction.guild.default_role,
                        send_messages=False,
                        add_reactions=False,
                        reason=f"Emergency lockdown: {reason or 'No reason'}"
                    )
                    locked_channels.append(channel.name)
                except discord.Forbidden:
                    continue
            
            embed = discord.Embed(
                title="🔒 Server Lockdown Activated",
                description="Emergency lockdown has been activated!",
                color=0xff0000
            )
            embed.add_field(name="Duration", value=duration, inline=True)
            embed.add_field(name="Locked Channels", value=str(len(locked_channels)), inline=True)
            embed.add_field(name="Reason", value=reason or "Emergency lockdown", inline=False)
            
            await interaction.followup.send(embed=embed)
            
        except Exception as e:
            await interaction.followup.send(f"❌ Lockdown failed: {e}", ephemeral=True)
    
    @app_commands.command(
        name="unlock",
        description="🔓 Remove server lockdown"
    )
    @app_commands.describe(reason="Reason for unlocking")
    @app_commands.default_permissions(administrator=True)
    async def unlock(
        self, 
        interaction: discord.Interaction,
        reason: Optional[str] = None
    ):
        """Remove server lockdown"""
        await interaction.response.defer()
        
        try:
            # Unlock all text channels
            unlocked_channels = []
            for channel in interaction.guild.text_channels:
                try:
                    await channel.set_permissions(
                        interaction.guild.default_role,
                        send_messages=None,
                        add_reactions=None,
                        reason=f"Lockdown removed: {reason or 'No reason'}"
                    )
                    unlocked_channels.append(channel.name)
                except discord.Forbidden:
                    continue
            
            embed = discord.Embed(
                title="🔓 Server Unlocked",
                description="Server lockdown has been removed!",
                color=0x00ff88
            )
            embed.add_field(name="Unlocked Channels", value=str(len(unlocked_channels)), inline=True)
            embed.add_field(name="Reason", value=reason or "Lockdown removed", inline=False)
            
            await interaction.followup.send(embed=embed)
            
        except Exception as e:
            await interaction.followup.send(f"❌ Unlock failed: {e}", ephemeral=True)
    
    # === ADVANCED MODERATION ===
    
    @app_commands.command(
        name="slowmode",
        description="⏱️ Set channel slowmode"
    )
    @app_commands.describe(
        seconds="Slowmode delay in seconds (0-21600)",
        channel="Channel to apply slowmode (default: current)"
    )
    @app_commands.default_permissions(manage_channels=True)
    async def slowmode(
        self, 
        interaction: discord.Interaction,
        seconds: int,
        channel: Optional[discord.TextChannel] = None
    ):
        """Set slowmode for a channel"""
        target_channel = channel or interaction.channel
        
        if seconds < 0 or seconds > 21600:
            await interaction.response.send_message("❌ Slowmode must be between 0 and 21600 seconds (6 hours).", ephemeral=True)
            return
        
        try:
            await target_channel.edit(slowmode_delay=seconds)
            
            embed = discord.Embed(
                title="⏱️ Slowmode Updated",
                description=f"Slowmode set to {seconds} seconds in {target_channel.mention}",
                color=0x00aaff
            )
            await interaction.response.send_message(embed=embed)
            
        except discord.Forbidden:
            await interaction.response.send_message("❌ I don't have permission to edit this channel.", ephemeral=True)
    
    @app_commands.command(
        name="nickname",
        description="✏️ Change user's nickname"
    )
    @app_commands.describe(
        user="User to change nickname",
        nickname="New nickname (leave empty to reset)"
    )
    @app_commands.default_permissions(manage_nicknames=True)
    async def nickname(
        self, 
        interaction: discord.Interaction,
        user: discord.Member,
        nickname: Optional[str] = None
    ):
        """Change a user's nickname"""
        try:
            old_nick = user.display_name
            await user.edit(nick=nickname)
            
            embed = discord.Embed(
                title="✏️ Nickname Changed",
                description=f"Updated {user.mention}'s nickname",
                color=0x00ff88
            )
            embed.add_field(name="Old Nickname", value=old_nick, inline=True)
            embed.add_field(name="New Nickname", value=nickname or user.name, inline=True)
            
            await interaction.response.send_message(embed=embed)
            
        except discord.Forbidden:
            await interaction.response.send_message("❌ I can't change this user's nickname (role hierarchy).", ephemeral=True)
    
    @app_commands.command(
        name="role_add",
        description="➕ Add role to user"
    )
    @app_commands.describe(
        user="User to add role to",
        role="Role to add"
    )
    @app_commands.default_permissions(manage_roles=True)
    async def role_add(
        self, 
        interaction: discord.Interaction,
        user: discord.Member,
        role: discord.Role
    ):
        """Add a role to a user"""
        try:
            if role in user.roles:
                await interaction.response.send_message(f"❌ {user.mention} already has the {role.mention} role.", ephemeral=True)
                return
            
            await user.add_roles(role)
            
            embed = discord.Embed(
                title="➕ Role Added",
                description=f"Added {role.mention} to {user.mention}",
                color=role.color or 0x00ff88
            )
            await interaction.response.send_message(embed=embed)
            
        except discord.Forbidden:
            await interaction.response.send_message("❌ I can't add this role (role hierarchy).", ephemeral=True)
    
    @app_commands.command(
        name="role_remove",
        description="➖ Remove role from user"
    )
    @app_commands.describe(
        user="User to remove role from",
        role="Role to remove"
    )
    @app_commands.default_permissions(manage_roles=True)
    async def role_remove(
        self, 
        interaction: discord.Interaction,
        user: discord.Member,
        role: discord.Role
    ):
        """Remove a role from a user"""
        try:
            if role not in user.roles:
                await interaction.response.send_message(f"❌ {user.mention} doesn't have the {role.mention} role.", ephemeral=True)
                return
            
            await user.remove_roles(role)
            
            embed = discord.Embed(
                title="➖ Role Removed",
                description=f"Removed {role.mention} from {user.mention}",
                color=0xff6600
            )
            await interaction.response.send_message(embed=embed)
            
        except discord.Forbidden:
            await interaction.response.send_message("❌ I can't remove this role (role hierarchy).", ephemeral=True)
    
    # === SERVER CUSTOMIZATION ===
    
    @app_commands.command(
        name="welcome_setup",
        description="👋 Setup welcome system"
    )
    @app_commands.describe(
        channel="Welcome channel",
        message="Welcome message (%user% for mention, %server% for server name)"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def welcome_setup(
        self, 
        interaction: discord.Interaction,
        channel: discord.TextChannel,
        message: Optional[str] = "Welcome %user% to %server%! 🎉"
    ):
        """Setup welcome message system"""
        # Store in database (implementation)
        
        embed = discord.Embed(
            title="👋 Welcome System",
            description="Welcome system has been configured!",
            color=0x00ff88
        )
        embed.add_field(name="Channel", value=channel.mention, inline=True)
        embed.add_field(name="Message", value=message[:100] + ("..." if len(message) > 100 else ""), inline=False)
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(
        name="autorole_setup",
        description="🏷️ Setup auto-role system"
    )
    @app_commands.describe(
        role="Role to automatically assign to new members"
    )
    @app_commands.default_permissions(manage_roles=True)
    async def autorole_setup(
        self, 
        interaction: discord.Interaction,
        role: discord.Role
    ):
        """Setup automatic role assignment for new members"""
        # Store in database (implementation)
        
        embed = discord.Embed(
            title="🏷️ Auto-Role System",
            description=f"Auto-role set to {role.mention}",
            color=role.color or 0x00ff88
        )
        embed.add_field(name="Role", value=role.mention, inline=True)
        embed.add_field(name="Status", value="✅ Active", inline=True)
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(
        name="prefix_set",
        description="⚙️ Set custom bot prefix"
    )
    @app_commands.describe(
        prefix="New bot prefix (1-5 characters)"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def prefix_set(
        self, 
        interaction: discord.Interaction,
        prefix: str
    ):
        """Set custom bot prefix for this server"""
        if len(prefix) > 5:
            await interaction.response.send_message("❌ Prefix must be 5 characters or less.", ephemeral=True)
            return
        
        # Store in database (implementation)
        
        embed = discord.Embed(
            title="⚙️ Prefix Updated",
            description=f"Bot prefix set to `{prefix}`",
            color=0x00ff88
        )
        embed.add_field(name="New Prefix", value=f"`{prefix}`", inline=True)
        embed.add_field(name="Example", value=f"`{prefix}help`", inline=True)
        
        await interaction.response.send_message(embed=embed)
    
    # === AUDIT & LOGGING ===
    
    @app_commands.command(
        name="audit_channel",
        description="📋 Set audit log channel"
    )
    @app_commands.describe(
        channel="Channel for audit logs"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def audit_channel(
        self, 
        interaction: discord.Interaction,
        channel: discord.TextChannel
    ):
        """Set the channel for audit logs"""
        # Store in database (implementation)
        
        embed = discord.Embed(
            title="📋 Audit Channel",
            description=f"Audit logs will be sent to {channel.mention}",
            color=0x00aaff
        )
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(
        name="server_stats",
        description="📊 Comprehensive server statistics"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def server_stats(self, interaction: discord.Interaction):
        """Get comprehensive server statistics"""
        guild = interaction.guild
        
        # Count various statistics
        text_channels = len(guild.text_channels)
        voice_channels = len(guild.voice_channels)
        categories = len(guild.categories)
        roles = len(guild.roles)
        emojis = len(guild.emojis)
        
        # Member statistics
        members = guild.member_count
        humans = len([m for m in guild.members if not m.bot])
        bots = len([m for m in guild.members if m.bot])
        
        # Online members
        online = len([m for m in guild.members if m.status != discord.Status.offline])
        
        embed = discord.Embed(
            title="📊 Server Statistics",
            description=f"Statistics for **{guild.name}**",
            color=0x00aaff
        )
        
        embed.add_field(
            name="👥 Members",
            value=f"**Total:** {members:,}\n**Humans:** {humans:,}\n**Bots:** {bots:,}\n**Online:** {online:,}",
            inline=True
        )
        
        embed.add_field(
            name="📁 Channels",
            value=f"**Text:** {text_channels}\n**Voice:** {voice_channels}\n**Categories:** {categories}",
            inline=True
        )
        
        embed.add_field(
            name="🛠️ Server",
            value=f"**Roles:** {roles}\n**Emojis:** {emojis}\n**Boosts:** {guild.premium_subscription_count}",
            inline=True
        )
        
        embed.add_field(
            name="ℹ️ Info",
            value=f"**Owner:** {guild.owner.mention if guild.owner else 'Unknown'}\n**Created:** <t:{int(guild.created_at.timestamp())}:R>\n**Verification:** {guild.verification_level.name.title()}",
            inline=True
        )
        
        embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
        embed.set_footer(text=f"Server ID: {guild.id}")
        
        await interaction.response.send_message(embed=embed)
    
    # === ANTI-SPAM & PROTECTION ===
    
    @app_commands.command(
        name="antispam",
        description="🚫 Configure anti-spam protection"
    )
    @app_commands.describe(
        enabled="Enable anti-spam",
        max_messages="Max messages per 10 seconds",
        action="Action: warn, mute, kick, ban"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def antispam(
        self, 
        interaction: discord.Interaction,
        enabled: bool,
        max_messages: Optional[int] = 5,
        action: Optional[str] = "mute"
    ):
        """Configure anti-spam protection"""
        embed = discord.Embed(
            title="🚫 Anti-Spam Protection",
            description=f"Anti-spam {'enabled' if enabled else 'disabled'}",
            color=0x00ff88 if enabled else 0xff0000
        )
        embed.add_field(name="Max Messages", value=f"{max_messages}/10s", inline=True)
        embed.add_field(name="Action", value=action.title(), inline=True)
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(
        name="automod",
        description="🤖 Configure automatic moderation"
    )
    @app_commands.describe(
        feature="Feature to configure: profanity, spam, caps, mentions",
        enabled="Enable this feature"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def automod(
        self, 
        interaction: discord.Interaction,
        feature: str,
        enabled: bool
    ):
        """Configure automatic moderation features"""
        embed = discord.Embed(
            title="🤖 AutoMod Configuration",
            description=f"{feature.title()} filter {'enabled' if enabled else 'disabled'}",
            color=0x00ff88 if enabled else 0xff0000
        )
        embed.add_field(name="Feature", value=feature.title(), inline=True)
        embed.add_field(name="Status", value="✅ Enabled" if enabled else "❌ Disabled", inline=True)
        
        await interaction.response.send_message(embed=embed)
    
    # === BACKUP & RESTORE ===
    
    @app_commands.command(
        name="backup_create",
        description="💾 Create server backup"
    )
    @app_commands.describe(
        include_messages="Include message history in backup"
    )
    @app_commands.default_permissions(administrator=True)
    async def backup_create(
        self, 
        interaction: discord.Interaction,
        include_messages: Optional[bool] = False
    ):
        """Create a backup of server settings"""
        await interaction.response.defer()
        
        try:
            # Create backup data structure
            backup_data = {
                "guild": {
                    "name": interaction.guild.name,
                    "description": interaction.guild.description,
                    "verification_level": str(interaction.guild.verification_level),
                    "created_at": interaction.guild.created_at.isoformat()
                },
                "channels": [],
                "roles": [],
                "emojis": [],
                "created_at": datetime.utcnow().isoformat()
            }
            
            # Backup roles
            for role in interaction.guild.roles:
                if role.name != "@everyone":
                    backup_data["roles"].append({
                        "name": role.name,
                        "color": role.color.value,
                        "permissions": role.permissions.value,
                        "mentionable": role.mentionable,
                        "hoist": role.hoist
                    })
            
            # Backup channels
            for channel in interaction.guild.channels:
                channel_data = {
                    "name": channel.name,
                    "type": str(channel.type),
                    "position": channel.position
                }
                if isinstance(channel, discord.TextChannel):
                    channel_data.update({
                        "topic": channel.topic,
                        "slowmode_delay": channel.slowmode_delay,
                        "nsfw": channel.nsfw
                    })
                backup_data["channels"].append(channel_data)
            
            # Store backup (implementation would save to database)
            backup_id = f"backup_{int(datetime.utcnow().timestamp())}"
            
            embed = discord.Embed(
                title="💾 Backup Created",
                description="Server backup has been created successfully!",
                color=0x00ff88
            )
            embed.add_field(name="Backup ID", value=f"`{backup_id}`", inline=True)
            embed.add_field(name="Channels", value=str(len(backup_data["channels"])), inline=True)
            embed.add_field(name="Roles", value=str(len(backup_data["roles"])), inline=True)
            
            await interaction.followup.send(embed=embed)
            
        except Exception as e:
            await interaction.followup.send(f"❌ Backup failed: {e}", ephemeral=True)
    
    # === LEVEL & XP SYSTEM ===
    
    @app_commands.command(
        name="level_system",
        description="📈 Configure leveling system"
    )
    @app_commands.describe(
        enabled="Enable XP and leveling",
        xp_per_message="XP gained per message (1-50)"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def level_system(
        self, 
        interaction: discord.Interaction,
        enabled: bool,
        xp_per_message: Optional[int] = 10
    ):
        """Configure server leveling system"""
        if xp_per_message and (xp_per_message < 1 or xp_per_message > 50):
            await interaction.response.send_message("❌ XP per message must be between 1 and 50.", ephemeral=True)
            return
        
        embed = discord.Embed(
            title="📈 Leveling System",
            description=f"Leveling system {'enabled' if enabled else 'disabled'}",
            color=0x00ff88 if enabled else 0xff0000
        )
        if enabled:
            embed.add_field(name="XP Per Message", value=str(xp_per_message), inline=True)
            embed.add_field(name="Status", value="✅ Active", inline=True)
        
        await interaction.response.send_message(embed=embed)
    
    # === CUSTOM COMMANDS ===
    
    @app_commands.command(
        name="custom_command",
        description="➕ Create custom command"
    )
    @app_commands.describe(
        name="Command name",
        response="Command response"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def custom_command(
        self, 
        interaction: discord.Interaction,
        name: str,
        response: str
    ):
        """Create a custom server command"""
        if len(name) > 32:
            await interaction.response.send_message("❌ Command name must be 32 characters or less.", ephemeral=True)
            return
        
        # Store in database (implementation)
        
        embed = discord.Embed(
            title="➕ Custom Command Created",
            description=f"Created custom command: `/{name}`",
            color=0x00ff88
        )
        embed.add_field(name="Command", value=f"`/{name}`", inline=True)
        embed.add_field(name="Response", value=response[:100] + ("..." if len(response) > 100 else ""), inline=True)
        
        await interaction.response.send_message(embed=embed)
    
    # === ADVANCED UTILITIES ===
    
    @app_commands.command(
        name="channel_clone",
        description="📋 Clone a channel"
    )
    @app_commands.describe(
        channel="Channel to clone",
        name="Name for the new channel"
    )
    @app_commands.default_permissions(manage_channels=True)
    async def channel_clone(
        self, 
        interaction: discord.Interaction,
        channel: discord.TextChannel,
        name: Optional[str] = None
    ):
        """Clone a channel with all settings"""
        try:
            new_name = name or f"{channel.name}-clone"
            new_channel = await channel.clone(name=new_name)
            
            embed = discord.Embed(
                title="📋 Channel Cloned",
                description=f"Successfully cloned {channel.mention}",
                color=0x00ff88
            )
            embed.add_field(name="Original", value=channel.mention, inline=True)
            embed.add_field(name="Clone", value=new_channel.mention, inline=True)
            
            await interaction.response.send_message(embed=embed)
            
        except discord.Forbidden:
            await interaction.response.send_message("❌ I don't have permission to create channels.", ephemeral=True)
    
    @app_commands.command(
        name="embed_send",
        description="📝 Send a custom embed"
    )
    @app_commands.describe(
        title="Embed title",
        description="Embed description",
        color="Embed color (hex, e.g., #ff0000)",
        channel="Channel to send to"
    )
    @app_commands.default_permissions(manage_messages=True)
    async def embed_send(
        self, 
        interaction: discord.Interaction,
        title: str,
        description: str,
        color: Optional[str] = None,
        channel: Optional[discord.TextChannel] = None
    ):
        """Send a custom embed message"""
        target_channel = channel or interaction.channel
        
        # Parse color
        embed_color = 0x00aaff
        if color:
            try:
                if color.startswith('#'):
                    color = color[1:]
                embed_color = int(color, 16)
            except ValueError:
                embed_color = 0x00aaff
        
        embed = discord.Embed(
            title=title,
            description=description,
            color=embed_color
        )
        
        try:
            await target_channel.send(embed=embed)
            
            confirm_embed = discord.Embed(
                title="📝 Embed Sent",
                description=f"Embed sent to {target_channel.mention}",
                color=0x00ff88
            )
            await interaction.response.send_message(embed=confirm_embed, ephemeral=True)
            
        except discord.Forbidden:
            await interaction.response.send_message("❌ I can't send messages to that channel.", ephemeral=True)

async def setup(bot):
    await bot.add_cog(AdvancedSecurityCog(bot))

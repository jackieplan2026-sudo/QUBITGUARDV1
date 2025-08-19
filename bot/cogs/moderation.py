#!/usr/bin/env python3
"""
QUBITGUARD - Advanced Moderation Cog
Enterprise-grade moderation system for large Discord communities (20,000+ members)

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import asyncio
import re
from datetime import datetime, timedelta
from typing import Optional, Union, List, Dict, Any

import discord
from discord.ext import commands, tasks
from discord import app_commands

from shared.logger import get_logger

class ModerationCog(commands.Cog):
    """
    Enterprise-Grade Moderation System
    
    Features designed for large communities:
    - Mass moderation actions
    - Advanced user management
    - Comprehensive logging
    - Automated punishment systems
    - Appeal management
    - Detailed audit trails
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.logger = get_logger("Moderation")
        
        # Temporary punishment tracking
        self.temp_bans = {}
        self.temp_mutes = {}
        self.temp_timeouts = {}
        
        # Start background tasks
        self.check_temporary_punishments.start()
        
    def cog_unload(self):
        """Clean up when cog is unloaded"""
        self.check_temporary_punishments.cancel()
    
    # === CORE MODERATION COMMANDS ===
    
    @app_commands.command(
        name="ban",
        description="🔨 Ban a user from the server"
    )
    @app_commands.describe(
        user="User to ban",
        reason="Reason for the ban",
        delete_days="Days of messages to delete (0-7)",
        duration="Temporary ban duration (e.g., 1d, 2h, 30m)"
    )
    @app_commands.default_permissions(ban_members=True)
    async def ban(
        self, 
        interaction: discord.Interaction,
        user: Union[discord.Member, discord.User],
        reason: Optional[str] = None,
        delete_days: Optional[int] = 0,
        duration: Optional[str] = None
    ):
        """Ban a user with advanced options"""
        await interaction.response.defer()
        
        try:
            # Validate parameters
            if delete_days and (delete_days < 0 or delete_days > 7):
                await interaction.followup.send("❌ Delete days must be between 0 and 7.", ephemeral=True)
                return
            
            # Parse duration if provided
            ban_until = None
            if duration:
                ban_until = self.parse_duration(duration)
                if not ban_until:
                    await interaction.followup.send("❌ Invalid duration format. Use examples: 1d, 2h, 30m", ephemeral=True)
                    return
            
            # Check hierarchy
            if isinstance(user, discord.Member):
                if not self.can_moderate(interaction.user, user):
                    await interaction.followup.send("❌ You cannot ban this user due to role hierarchy.", ephemeral=True)
                    return
            
            # Perform ban
            ban_reason = reason or f"Banned by {interaction.user} (No reason provided)"
            await interaction.guild.ban(
                user, 
                reason=ban_reason,
                delete_message_days=delete_days or 0
            )
            
            # Store temporary ban if duration specified
            if ban_until:
                self.temp_bans[f"{interaction.guild.id}:{user.id}"] = {
                    'expires': ban_until,
                    'moderator': interaction.user.id,
                    'reason': ban_reason
                }
            
            # Create response embed
            embed = discord.Embed(
                title="🔨 User Banned",
                description=f"Successfully banned {user.mention}",
                color=0xff0000
            )
            
            embed.add_field(name="👤 User", value=f"{user} ({user.id})", inline=True)
            embed.add_field(name="👮 Moderator", value=interaction.user.mention, inline=True)
            embed.add_field(name="📝 Reason", value=reason or "No reason provided", inline=False)
            
            if delete_days:
                embed.add_field(name="🗑️ Messages Deleted", value=f"{delete_days} days", inline=True)
            
            if ban_until:
                embed.add_field(name="⏰ Duration", value=f"Until <t:{int(ban_until.timestamp())}:F>", inline=True)
            else:
                embed.add_field(name="⏰ Duration", value="Permanent", inline=True)
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed)
            
            # Log to moderation channel
            await self.log_moderation_action(interaction.guild, "ban", user, interaction.user, reason, duration)
            
            # Try to DM user
            try:
                dm_embed = discord.Embed(
                    title="🔨 You've been banned",
                    description=f"You have been banned from **{interaction.guild.name}**",
                    color=0xff0000
                )
                dm_embed.add_field(name="📝 Reason", value=reason or "No reason provided", inline=False)
                if ban_until:
                    dm_embed.add_field(name="⏰ Duration", value=f"Until <t:{int(ban_until.timestamp())}:F>", inline=False)
                await user.send(embed=dm_embed)
            except discord.Forbidden:
                pass
                
            self.logger.info(
                "User banned",
                guild_id=interaction.guild.id,
                user_id=user.id,
                moderator_id=interaction.user.id,
                reason=reason,
                duration=duration,
                temporary=ban_until is not None
            )
            
        except discord.Forbidden:
            await interaction.followup.send("❌ I don't have permission to ban this user.", ephemeral=True)
        except Exception as e:
            self.logger.error(f"Error banning user: {e}")
            await interaction.followup.send("❌ An error occurred while banning the user.", ephemeral=True)
    
    @app_commands.command(
        name="unban",
        description="🔓 Unban a user from the server"
    )
    @app_commands.describe(
        user_id="User ID to unban",
        reason="Reason for unbanning"
    )
    @app_commands.default_permissions(ban_members=True)
    async def unban(
        self, 
        interaction: discord.Interaction,
        user_id: str,
        reason: Optional[str] = None
    ):
        """Unban a user by ID"""
        await interaction.response.defer()
        
        try:
            # Convert user_id to int
            try:
                user_id_int = int(user_id)
            except ValueError:
                await interaction.followup.send("❌ Invalid user ID format.", ephemeral=True)
                return
            
            # Get ban entry
            try:
                ban_entry = await interaction.guild.fetch_ban(discord.Object(id=user_id_int))
                user = ban_entry.user
            except discord.NotFound:
                await interaction.followup.send("❌ User is not banned.", ephemeral=True)
                return
            
            # Unban user
            unban_reason = reason or f"Unbanned by {interaction.user} (No reason provided)"
            await interaction.guild.unban(user, reason=unban_reason)
            
            # Remove from temp bans if exists
            temp_key = f"{interaction.guild.id}:{user_id_int}"
            if temp_key in self.temp_bans:
                del self.temp_bans[temp_key]
            
            # Create response embed
            embed = discord.Embed(
                title="🔓 User Unbanned",
                description=f"Successfully unbanned {user.mention}",
                color=0x00ff88
            )
            
            embed.add_field(name="👤 User", value=f"{user} ({user.id})", inline=True)
            embed.add_field(name="👮 Moderator", value=interaction.user.mention, inline=True)
            embed.add_field(name="📝 Reason", value=reason or "No reason provided", inline=False)
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed)
            
            # Log action
            await self.log_moderation_action(interaction.guild, "unban", user, interaction.user, reason)
            
            self.logger.info(
                "User unbanned",
                guild_id=interaction.guild.id,
                user_id=user_id_int,
                moderator_id=interaction.user.id,
                reason=reason
            )
            
        except discord.Forbidden:
            await interaction.followup.send("❌ I don't have permission to unban users.", ephemeral=True)
        except Exception as e:
            self.logger.error(f"Error unbanning user: {e}")
            await interaction.followup.send("❌ An error occurred while unbanning the user.", ephemeral=True)
    
    @app_commands.command(
        name="kick",
        description="👢 Kick a user from the server"
    )
    @app_commands.describe(
        user="User to kick",
        reason="Reason for the kick"
    )
    @app_commands.default_permissions(kick_members=True)
    async def kick(
        self, 
        interaction: discord.Interaction,
        user: discord.Member,
        reason: Optional[str] = None
    ):
        """Kick a user from the server"""
        await interaction.response.defer()
        
        try:
            # Check hierarchy
            if not self.can_moderate(interaction.user, user):
                await interaction.followup.send("❌ You cannot kick this user due to role hierarchy.", ephemeral=True)
                return
            
            # Kick user
            kick_reason = reason or f"Kicked by {interaction.user} (No reason provided)"
            await user.kick(reason=kick_reason)
            
            # Create response embed
            embed = discord.Embed(
                title="👢 User Kicked",
                description=f"Successfully kicked {user.mention}",
                color=0xffaa00
            )
            
            embed.add_field(name="👤 User", value=f"{user} ({user.id})", inline=True)
            embed.add_field(name="👮 Moderator", value=interaction.user.mention, inline=True)
            embed.add_field(name="📝 Reason", value=reason or "No reason provided", inline=False)
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed)
            
            # Log action
            await self.log_moderation_action(interaction.guild, "kick", user, interaction.user, reason)
            
            # Try to DM user
            try:
                dm_embed = discord.Embed(
                    title="👢 You've been kicked",
                    description=f"You have been kicked from **{interaction.guild.name}**",
                    color=0xffaa00
                )
                dm_embed.add_field(name="📝 Reason", value=reason or "No reason provided", inline=False)
                await user.send(embed=dm_embed)
            except discord.Forbidden:
                pass
            
            self.logger.info(
                "User kicked",
                guild_id=interaction.guild.id,
                user_id=user.id,
                moderator_id=interaction.user.id,
                reason=reason
            )
            
        except discord.Forbidden:
            await interaction.followup.send("❌ I don't have permission to kick this user.", ephemeral=True)
        except Exception as e:
            self.logger.error(f"Error kicking user: {e}")
            await interaction.followup.send("❌ An error occurred while kicking the user.", ephemeral=True)
    
    @app_commands.command(
        name="mute",
        description="🔇 Mute a user (timeout)"
    )
    @app_commands.describe(
        user="User to mute",
        duration="Mute duration (e.g., 10m, 1h, 1d)",
        reason="Reason for the mute"
    )
    @app_commands.default_permissions(moderate_members=True)
    async def mute(
        self, 
        interaction: discord.Interaction,
        user: discord.Member,
        duration: str,
        reason: Optional[str] = None
    ):
        """Timeout/mute a user"""
        await interaction.response.defer()
        
        try:
            # Check hierarchy
            if not self.can_moderate(interaction.user, user):
                await interaction.followup.send("❌ You cannot mute this user due to role hierarchy.", ephemeral=True)
                return
            
            # Parse duration
            mute_until = self.parse_duration(duration)
            if not mute_until:
                await interaction.followup.send("❌ Invalid duration format. Use examples: 10m, 1h, 1d", ephemeral=True)
                return
            
            # Check max timeout duration (28 days)
            if mute_until > datetime.utcnow() + timedelta(days=28):
                await interaction.followup.send("❌ Maximum timeout duration is 28 days.", ephemeral=True)
                return
            
            # Apply timeout
            mute_reason = reason or f"Muted by {interaction.user} (No reason provided)"
            await user.timeout(mute_until, reason=mute_reason)
            
            # Create response embed
            embed = discord.Embed(
                title="🔇 User Muted",
                description=f"Successfully muted {user.mention}",
                color=0xff6600
            )
            
            embed.add_field(name="👤 User", value=f"{user} ({user.id})", inline=True)
            embed.add_field(name="👮 Moderator", value=interaction.user.mention, inline=True)
            embed.add_field(name="⏰ Duration", value=f"Until <t:{int(mute_until.timestamp())}:F>", inline=True)
            embed.add_field(name="📝 Reason", value=reason or "No reason provided", inline=False)
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed)
            
            # Log action
            await self.log_moderation_action(interaction.guild, "mute", user, interaction.user, reason, duration)
            
            # Try to DM user
            try:
                dm_embed = discord.Embed(
                    title="🔇 You've been muted",
                    description=f"You have been muted in **{interaction.guild.name}**",
                    color=0xff6600
                )
                dm_embed.add_field(name="📝 Reason", value=reason or "No reason provided", inline=False)
                dm_embed.add_field(name="⏰ Duration", value=f"Until <t:{int(mute_until.timestamp())}:F>", inline=False)
                await user.send(embed=dm_embed)
            except discord.Forbidden:
                pass
            
            self.logger.info(
                "User muted",
                guild_id=interaction.guild.id,
                user_id=user.id,
                moderator_id=interaction.user.id,
                reason=reason,
                duration=duration,
                until=mute_until
            )
            
        except discord.Forbidden:
            await interaction.followup.send("❌ I don't have permission to mute this user.", ephemeral=True)
        except Exception as e:
            self.logger.error(f"Error muting user: {e}")
            await interaction.followup.send("❌ An error occurred while muting the user.", ephemeral=True)
    
    @app_commands.command(
        name="unmute",
        description="🔊 Unmute a user (remove timeout)"
    )
    @app_commands.describe(
        user="User to unmute",
        reason="Reason for unmuting"
    )
    @app_commands.default_permissions(moderate_members=True)
    async def unmute(
        self, 
        interaction: discord.Interaction,
        user: discord.Member,
        reason: Optional[str] = None
    ):
        """Remove timeout from a user"""
        await interaction.response.defer()
        
        try:
            # Check if user is muted
            if not user.timed_out_until:
                await interaction.followup.send("❌ User is not currently muted.", ephemeral=True)
                return
            
            # Remove timeout
            unmute_reason = reason or f"Unmuted by {interaction.user} (No reason provided)"
            await user.timeout(None, reason=unmute_reason)
            
            # Create response embed
            embed = discord.Embed(
                title="🔊 User Unmuted",
                description=f"Successfully unmuted {user.mention}",
                color=0x00ff88
            )
            
            embed.add_field(name="👤 User", value=f"{user} ({user.id})", inline=True)
            embed.add_field(name="👮 Moderator", value=interaction.user.mention, inline=True)
            embed.add_field(name="📝 Reason", value=reason or "No reason provided", inline=False)
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed)
            
            # Log action
            await self.log_moderation_action(interaction.guild, "unmute", user, interaction.user, reason)
            
            self.logger.info(
                "User unmuted",
                guild_id=interaction.guild.id,
                user_id=user.id,
                moderator_id=interaction.user.id,
                reason=reason
            )
            
        except discord.Forbidden:
            await interaction.followup.send("❌ I don't have permission to unmute this user.", ephemeral=True)
        except Exception as e:
            self.logger.error(f"Error unmuting user: {e}")
            await interaction.followup.send("❌ An error occurred while unmuting the user.", ephemeral=True)
    
    @app_commands.command(
        name="warn",
        description="⚠️ Warn a user"
    )
    @app_commands.describe(
        user="User to warn",
        reason="Reason for the warning"
    )
    @app_commands.default_permissions(moderate_members=True)
    async def warn(
        self, 
        interaction: discord.Interaction,
        user: discord.Member,
        reason: str
    ):
        """Issue a warning to a user"""
        await interaction.response.defer()
        
        try:
            # Create response embed
            embed = discord.Embed(
                title="⚠️ User Warned",
                description=f"Successfully warned {user.mention}",
                color=0xffff00
            )
            
            embed.add_field(name="👤 User", value=f"{user} ({user.id})", inline=True)
            embed.add_field(name="👮 Moderator", value=interaction.user.mention, inline=True)
            embed.add_field(name="📝 Reason", value=reason, inline=False)
            
            # Get user's warning count
            warning_count = await self.get_user_warnings(interaction.guild.id, user.id)
            warning_count += 1
            
            embed.add_field(name="🚨 Total Warnings", value=str(warning_count), inline=True)
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed)
            
            # Log action
            await self.log_moderation_action(interaction.guild, "warn", user, interaction.user, reason)
            
            # Update warning count in database
            await self.add_user_warning(interaction.guild.id, user.id, interaction.user.id, reason)
            
            # Try to DM user
            try:
                dm_embed = discord.Embed(
                    title="⚠️ You've been warned",
                    description=f"You have received a warning in **{interaction.guild.name}**",
                    color=0xffff00
                )
                dm_embed.add_field(name="📝 Reason", value=reason, inline=False)
                dm_embed.add_field(name="🚨 Total Warnings", value=str(warning_count), inline=False)
                await user.send(embed=dm_embed)
            except discord.Forbidden:
                pass
            
            # Check for auto-punishment based on warning count
            await self.check_auto_punishment(interaction.guild, user, warning_count)
            
            self.logger.info(
                "User warned",
                guild_id=interaction.guild.id,
                user_id=user.id,
                moderator_id=interaction.user.id,
                reason=reason,
                warning_count=warning_count
            )
            
        except Exception as e:
            self.logger.error(f"Error warning user: {e}")
            await interaction.followup.send("❌ An error occurred while warning the user.", ephemeral=True)
    
    # === MASS MODERATION COMMANDS ===
    
    @app_commands.command(
        name="mass_ban",
        description="🔨 Mass ban multiple users (Admin only)"
    )
    @app_commands.describe(
        user_ids="Space-separated list of user IDs",
        reason="Reason for mass ban",
        delete_days="Days of messages to delete (0-7)"
    )
    @app_commands.default_permissions(administrator=True)
    async def mass_ban(
        self, 
        interaction: discord.Interaction,
        user_ids: str,
        reason: Optional[str] = None,
        delete_days: Optional[int] = 0
    ):
        """Ban multiple users at once"""
        await interaction.response.defer()
        
        try:
            # Parse user IDs
            id_list = [id.strip() for id in user_ids.split() if id.strip().isdigit()]
            
            if not id_list:
                await interaction.followup.send("❌ No valid user IDs provided.", ephemeral=True)
                return
            
            if len(id_list) > 50:  # Safety limit
                await interaction.followup.send("❌ Maximum 50 users can be banned at once.", ephemeral=True)
                return
            
            # Process bans
            ban_reason = reason or f"Mass ban by {interaction.user} (No reason provided)"
            successful_bans = []
            failed_bans = []
            
            for user_id_str in id_list:
                try:
                    user_id = int(user_id_str)
                    user = discord.Object(id=user_id)
                    await interaction.guild.ban(user, reason=ban_reason, delete_message_days=delete_days or 0)
                    successful_bans.append(user_id)
                except Exception as e:
                    failed_bans.append((user_id_str, str(e)))
            
            # Create response embed
            embed = discord.Embed(
                title="🔨 Mass Ban Complete",
                description=f"Mass ban operation completed",
                color=0xff0000
            )
            
            embed.add_field(name="✅ Successfully Banned", value=str(len(successful_bans)), inline=True)
            embed.add_field(name="❌ Failed", value=str(len(failed_bans)), inline=True)
            embed.add_field(name="👮 Moderator", value=interaction.user.mention, inline=True)
            embed.add_field(name="📝 Reason", value=reason or "No reason provided", inline=False)
            
            if delete_days:
                embed.add_field(name="🗑️ Messages Deleted", value=f"{delete_days} days", inline=True)
            
            # Add failed bans details if any
            if failed_bans:
                failed_list = "\n".join([f"• {uid}: {error[:50]}" for uid, error in failed_bans[:5]])
                if len(failed_bans) > 5:
                    failed_list += f"\n... and {len(failed_bans) - 5} more"
                embed.add_field(name="❌ Failed Bans", value=f"```{failed_list}```", inline=False)
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed)
            
            self.logger.warning(
                "Mass ban executed",
                guild_id=interaction.guild.id,
                moderator_id=interaction.user.id,
                successful_bans=len(successful_bans),
                failed_bans=len(failed_bans),
                reason=reason
            )
            
        except Exception as e:
            self.logger.error(f"Error in mass ban: {e}")
            await interaction.followup.send("❌ An error occurred during mass ban operation.", ephemeral=True)
    
    @app_commands.command(
        name="purge",
        description="🗑️ Delete multiple messages"
    )
    @app_commands.describe(
        amount="Number of messages to delete (1-100)",
        user="Only delete messages from this user",
        contains="Only delete messages containing this text"
    )
    @app_commands.default_permissions(manage_messages=True)
    async def purge(
        self, 
        interaction: discord.Interaction,
        amount: int,
        user: Optional[discord.Member] = None,
        contains: Optional[str] = None
    ):
        """Purge messages with advanced filtering"""
        await interaction.response.defer(ephemeral=True)
        
        try:
            if amount < 1 or amount > 100:
                await interaction.followup.send("❌ Amount must be between 1 and 100.", ephemeral=True)
                return
            
            # Define check function for message filtering
            def check(message):
                if user and message.author != user:
                    return False
                if contains and contains.lower() not in message.content.lower():
                    return False
                return True
            
            # Purge messages
            deleted = await interaction.channel.purge(limit=amount, check=check)
            
            # Create response embed
            embed = discord.Embed(
                title="🗑️ Messages Purged",
                description=f"Successfully deleted {len(deleted)} messages",
                color=0x00ff88
            )
            
            embed.add_field(name="📊 Deleted", value=str(len(deleted)), inline=True)
            embed.add_field(name="👮 Moderator", value=interaction.user.mention, inline=True)
            embed.add_field(name="📍 Channel", value=interaction.channel.mention, inline=True)
            
            if user:
                embed.add_field(name="👤 Target User", value=user.mention, inline=True)
            
            if contains:
                embed.add_field(name="🔍 Containing", value=f"`{contains}`", inline=True)
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
            
            # Log action
            await self.log_moderation_action(
                interaction.guild, 
                "purge", 
                None, 
                interaction.user, 
                f"Deleted {len(deleted)} messages in {interaction.channel.mention}"
            )
            
            self.logger.info(
                "Messages purged",
                guild_id=interaction.guild.id,
                channel_id=interaction.channel.id,
                moderator_id=interaction.user.id,
                deleted_count=len(deleted),
                target_user=user.id if user else None,
                contains_filter=contains
            )
            
        except discord.Forbidden:
            await interaction.followup.send("❌ I don't have permission to delete messages.", ephemeral=True)
        except Exception as e:
            self.logger.error(f"Error purging messages: {e}")
            await interaction.followup.send("❌ An error occurred while purging messages.", ephemeral=True)
    
    # === USER INFORMATION COMMANDS ===
    
    @app_commands.command(
        name="userinfo",
        description="ℹ️ Get detailed information about a user"
    )
    @app_commands.describe(
        user="User to get information about"
    )
    async def userinfo(
        self, 
        interaction: discord.Interaction,
        user: Optional[discord.Member] = None
    ):
        """Get comprehensive user information"""
        await interaction.response.defer()
        
        try:
            target_user = user or interaction.user
            
            # Create main embed
            embed = discord.Embed(
                title="ℹ️ User Information",
                description=f"Detailed information for {target_user.mention}",
                color=target_user.color or discord.Color.default()
            )
            
            # Basic info
            embed.add_field(
                name="👤 Basic Info",
                value=f"**Username:** {target_user.name}\n"
                      f"**Display Name:** {target_user.display_name}\n"
                      f"**ID:** {target_user.id}\n"
                      f"**Bot:** {'Yes' if target_user.bot else 'No'}",
                inline=True
            )
            
            # Timestamps
            created_ago = discord.utils.format_dt(target_user.created_at, 'R')
            joined_ago = discord.utils.format_dt(target_user.joined_at, 'R') if target_user.joined_at else "Unknown"
            
            embed.add_field(
                name="📅 Dates",
                value=f"**Created:** {created_ago}\n"
                      f"**Joined:** {joined_ago}",
                inline=True
            )
            
            # Status info
            status_emoji = {
                discord.Status.online: "🟢",
                discord.Status.idle: "🟡",
                discord.Status.dnd: "🔴",
                discord.Status.offline: "⚫"
            }
            
            embed.add_field(
                name="📊 Status",
                value=f"**Status:** {status_emoji.get(target_user.status, '❓')} {target_user.status.name.title()}\n"
                      f"**Mobile:** {'Yes' if target_user.is_on_mobile() else 'No'}",
                inline=True
            )
            
            # Roles (limit to prevent embed overflow)
            if target_user.roles[1:]:  # Exclude @everyone
                roles = [role.mention for role in reversed(target_user.roles[1:])]
                roles_text = ", ".join(roles[:10])
                if len(target_user.roles) > 11:
                    roles_text += f" +{len(target_user.roles) - 11} more"
                embed.add_field(
                    name=f"🏷️ Roles ({len(target_user.roles) - 1})",
                    value=roles_text,
                    inline=False
                )
            
            # Permissions (if admin/mod viewing)
            if interaction.user.guild_permissions.manage_guild:
                key_perms = []
                if target_user.guild_permissions.administrator:
                    key_perms.append("Administrator")
                if target_user.guild_permissions.ban_members:
                    key_perms.append("Ban Members")
                if target_user.guild_permissions.kick_members:
                    key_perms.append("Kick Members")
                if target_user.guild_permissions.manage_messages:
                    key_perms.append("Manage Messages")
                if target_user.guild_permissions.manage_channels:
                    key_perms.append("Manage Channels")
                
                if key_perms:
                    embed.add_field(
                        name="🛡️ Key Permissions",
                        value=", ".join(key_perms),
                        inline=False
                    )
            
            # Activity
            if target_user.activities:
                activity_text = []
                for activity in target_user.activities[:3]:  # Show up to 3 activities
                    if activity.type == discord.ActivityType.playing:
                        activity_text.append(f"🎮 Playing **{activity.name}**")
                    elif activity.type == discord.ActivityType.listening:
                        activity_text.append(f"🎵 Listening to **{activity.name}**")
                    elif activity.type == discord.ActivityType.watching:
                        activity_text.append(f"📺 Watching **{activity.name}**")
                    elif activity.type == discord.ActivityType.streaming:
                        activity_text.append(f"🎥 Streaming **{activity.name}**")
                
                if activity_text:
                    embed.add_field(
                        name="🎯 Activity",
                        value="\n".join(activity_text),
                        inline=False
                    )
            
            # Moderation info (if admin/mod viewing)
            if interaction.user.guild_permissions.manage_guild:
                warning_count = await self.get_user_warnings(interaction.guild.id, target_user.id)
                embed.add_field(
                    name="⚖️ Moderation",
                    value=f"**Warnings:** {warning_count}\n"
                          f"**Muted:** {'Yes' if target_user.timed_out_until else 'No'}",
                    inline=True
                )
            
            embed.set_thumbnail(url=target_user.display_avatar.url)
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed)
            
        except Exception as e:
            self.logger.error(f"Error getting user info: {e}")
            await interaction.followup.send("❌ An error occurred while fetching user information.", ephemeral=True)
    
    @app_commands.command(
        name="warnings",
        description="⚠️ View user warnings"
    )
    @app_commands.describe(
        user="User to check warnings for"
    )
    @app_commands.default_permissions(moderate_members=True)
    async def warnings(
        self, 
        interaction: discord.Interaction,
        user: discord.Member
    ):
        """View a user's warning history"""
        await interaction.response.defer()
        
        try:
            # Get warnings from database
            warnings = await self.get_user_warning_history(interaction.guild.id, user.id)
            
            embed = discord.Embed(
                title="⚠️ Warning History",
                description=f"Warning history for {user.mention}",
                color=0xffff00
            )
            
            embed.add_field(
                name="📊 Total Warnings",
                value=str(len(warnings)),
                inline=True
            )
            
            if warnings:
                # Show recent warnings
                recent_warnings = warnings[-5:]  # Last 5 warnings
                warning_text = []
                
                for i, warning in enumerate(recent_warnings, 1):
                    moderator = self.bot.get_user(warning.get('moderator_id', 0))
                    mod_name = moderator.name if moderator else "Unknown"
                    timestamp = warning.get('timestamp', datetime.utcnow())
                    
                    warning_text.append(
                        f"**{i}.** {discord.utils.format_dt(timestamp, 'R')}\n"
                        f"   **Moderator:** {mod_name}\n"
                        f"   **Reason:** {warning.get('reason', 'No reason')[:100]}"
                    )
                
                embed.add_field(
                    name="📝 Recent Warnings",
                    value="\n\n".join(warning_text),
                    inline=False
                )
                
                if len(warnings) > 5:
                    embed.add_field(
                        name="ℹ️ Note",
                        value=f"Showing 5 most recent warnings out of {len(warnings)} total.",
                        inline=False
                    )
            else:
                embed.add_field(
                    name="✅ Clean Record",
                    value="This user has no warnings.",
                    inline=False
                )
            
            embed.set_thumbnail(url=user.display_avatar.url)
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed)
            
        except Exception as e:
            self.logger.error(f"Error getting warnings: {e}")
            await interaction.followup.send("❌ An error occurred while fetching warnings.", ephemeral=True)
    
    # === UTILITY FUNCTIONS ===
    
    def can_moderate(self, moderator: discord.Member, target: discord.Member) -> bool:
        """Check if moderator can moderate target based on role hierarchy"""
        if moderator.guild_permissions.administrator:
            return True
        
        if target.guild_permissions.administrator:
            return False
        
        return moderator.top_role > target.top_role
    
    def parse_duration(self, duration_str: str) -> Optional[datetime]:
        """Parse duration string and return datetime"""
        try:
            # Parse formats like "1d", "2h", "30m", "1d2h30m"
            duration_str = duration_str.lower().strip()
            
            # Extract numbers and units
            import re
            pattern = r'(\d+)([dhms])'
            matches = re.findall(pattern, duration_str)
            
            if not matches:
                return None
            
            total_seconds = 0
            for amount, unit in matches:
                amount = int(amount)
                if unit == 's':
                    total_seconds += amount
                elif unit == 'm':
                    total_seconds += amount * 60
                elif unit == 'h':
                    total_seconds += amount * 3600
                elif unit == 'd':
                    total_seconds += amount * 86400
            
            if total_seconds <= 0:
                return None
            
            return datetime.utcnow() + timedelta(seconds=total_seconds)
            
        except Exception:
            return None
    
    async def log_moderation_action(
        self, 
        guild: discord.Guild, 
        action: str, 
        target: Optional[Union[discord.Member, discord.User]], 
        moderator: discord.Member, 
        reason: Optional[str] = None,
        duration: Optional[str] = None
    ):
        """Log moderation action to moderation channel"""
        try:
            # Get mod log channel
            mod_channel = await self.get_mod_log_channel(guild.id)
            if not mod_channel:
                return
            
            # Create log embed
            embed = discord.Embed(
                title=f"🛡️ Moderation Action: {action.title()}",
                timestamp=datetime.utcnow(),
                color=self.get_action_color(action)
            )
            
            if target:
                embed.add_field(name="👤 Target", value=f"{target.mention} ({target.id})", inline=True)
            
            embed.add_field(name="👮 Moderator", value=f"{moderator.mention} ({moderator.id})", inline=True)
            
            if reason:
                embed.add_field(name="📝 Reason", value=reason[:1000], inline=False)
            
            if duration:
                embed.add_field(name="⏰ Duration", value=duration, inline=True)
            
            embed.set_footer(text=f"Action ID: {datetime.utcnow().timestamp()}")
            
            await mod_channel.send(embed=embed)
            
        except Exception as e:
            self.logger.error(f"Error logging moderation action: {e}")
    
    def get_action_color(self, action: str) -> int:
        """Get color for moderation action"""
        colors = {
            'ban': 0xff0000,
            'unban': 0x00ff88,
            'kick': 0xffaa00,
            'mute': 0xff6600,
            'unmute': 0x00ff88,
            'warn': 0xffff00,
            'purge': 0x6699ff
        }
        return colors.get(action.lower(), 0x99aabb)
    
    async def get_mod_log_channel(self, guild_id: int) -> Optional[discord.TextChannel]:
        """Get moderation log channel for guild"""
        try:
            # In a real implementation, get from database
            # For now, return None
            return None
        except Exception:
            return None
    
    async def get_user_warnings(self, guild_id: int, user_id: int) -> int:
        """Get number of warnings for user"""
        try:
            # In a real implementation, query database
            return 0
        except Exception:
            return 0
    
    async def get_user_warning_history(self, guild_id: int, user_id: int) -> List[Dict]:
        """Get user warning history"""
        try:
            # In a real implementation, query database
            return []
        except Exception:
            return []
    
    async def add_user_warning(self, guild_id: int, user_id: int, moderator_id: int, reason: str):
        """Add warning to database"""
        try:
            # In a real implementation, add to database
            pass
        except Exception as e:
            self.logger.error(f"Error adding warning: {e}")
    
    async def check_auto_punishment(self, guild: discord.Guild, user: discord.Member, warning_count: int):
        """Check if user should receive auto punishment based on warnings"""
        try:
            # In a real implementation, check guild settings for auto-punishment rules
            # Example: 3 warnings = 1h mute, 5 warnings = 1d ban
            if warning_count >= 5:
                # Auto ban for 1 day
                ban_until = datetime.utcnow() + timedelta(days=1)
                await guild.ban(user, reason=f"Auto-ban: {warning_count} warnings reached")
                self.temp_bans[f"{guild.id}:{user.id}"] = {
                    'expires': ban_until,
                    'moderator': self.bot.user.id,
                    'reason': f'Auto-ban: {warning_count} warnings'
                }
            elif warning_count >= 3:
                # Auto mute for 1 hour
                mute_until = datetime.utcnow() + timedelta(hours=1)
                await user.timeout(mute_until, reason=f"Auto-mute: {warning_count} warnings reached")
                
        except Exception as e:
            self.logger.error(f"Error in auto punishment: {e}")
    
    @tasks.loop(minutes=1)
    async def check_temporary_punishments(self):
        """Check and lift expired temporary punishments"""
        try:
            now = datetime.utcnow()
            
            # Check temporary bans
            expired_bans = []
            for key, ban_info in self.temp_bans.items():
                if now >= ban_info['expires']:
                    guild_id, user_id = map(int, key.split(':'))
                    guild = self.bot.get_guild(guild_id)
                    
                    if guild:
                        try:
                            user = discord.Object(id=user_id)
                            await guild.unban(user, reason="Temporary ban expired")
                            self.logger.info(f"Lifted temporary ban for user {user_id} in guild {guild_id}")
                        except discord.NotFound:
                            pass  # User not banned
                        except Exception as e:
                            self.logger.error(f"Error lifting temp ban: {e}")
                    
                    expired_bans.append(key)
            
            # Remove expired bans from tracking
            for key in expired_bans:
                del self.temp_bans[key]
                
        except Exception as e:
            self.logger.error(f"Error checking temporary punishments: {e}")

async def setup(bot):
    await bot.add_cog(ModerationCog(bot))

#!/usr/bin/env python3
"""
QUBITGUARD - Quantum Verification Cog
Advanced quantum-grade verification system with 15-minute expiring codes

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import asyncio
from datetime import datetime, timedelta
from typing import Optional, Dict, Any

import discord
from discord.ext import commands
from discord import app_commands

from shared.logger import get_logger

class VerificationCog(commands.Cog):
    """
    Quantum-Grade Verification System
    
    Features:
    - Generate quantum verification codes with 15-minute expiry
    - Admin-controlled key regeneration and revocation
    - Advanced cryptographic security
    - Anti-brute force protection
    - Comprehensive verification management
    """
    
    def __init__(self, bot):
        self.bot = bot
        self.logger = get_logger("Verification")
        
    @app_commands.command(
        name="verify",
        description="🛡️ Generate a quantum verification code"
    )
    @app_commands.describe(
        user="User to generate verification code for (admin only)",
        custom_expiry="Custom expiry time in minutes (default: 15)"
    )
    async def verify(
        self, 
        interaction: discord.Interaction,
        user: Optional[discord.Member] = None,
        custom_expiry: Optional[int] = None
    ):
        """Generate a new quantum verification code"""
        await interaction.response.defer(ephemeral=True)
        
        try:
            target_user = user or interaction.user
            
            # Check permissions for generating codes for other users
            if user and user != interaction.user:
                if not interaction.user.guild_permissions.manage_guild:
                    embed = discord.Embed(
                        title="❌ Permission Denied",
                        description="You need `Manage Server` permission to generate codes for other users.",
                        color=0xff0000
                    )
                    await interaction.followup.send(embed=embed, ephemeral=True)
                    return
            
            # Validate custom expiry
            if custom_expiry:
                if custom_expiry < 1 or custom_expiry > 60:
                    embed = discord.Embed(
                        title="❌ Invalid Expiry",
                        description="Custom expiry must be between 1 and 60 minutes.",
                        color=0xff0000
                    )
                    await interaction.followup.send(embed=embed, ephemeral=True)
                    return
            
            # Generate quantum verification code
            code_obj = await self.bot.quantum_verification.generate_verification_code(
                guild_id=interaction.guild.id,
                user_id=target_user.id,
                payload={
                    "verification_type": "user_verification",
                    "guild_name": interaction.guild.name,
                    "user_name": str(target_user),
                    "generated_by": str(interaction.user)
                },
                expiry_minutes=custom_expiry
            )
            
            # Create verification embed
            embed = discord.Embed(
                title="🛡️ Quantum Verification Code Generated",
                description="Your quantum-grade verification code has been generated with advanced cryptographic security.",
                color=0x00ff88
            )
            
            embed.add_field(
                name="🔐 Verification Code",
                value=f"```{code_obj.verification_code}```",
                inline=False
            )
            
            embed.add_field(
                name="⏰ Expires",
                value=f"<t:{int(code_obj.expires_at.timestamp())}:R>",
                inline=True
            )
            
            embed.add_field(
                name="🔒 Security Level",
                value="**QUANTUM GRADE**",
                inline=True
            )
            
            embed.add_field(
                name="📋 Usage Instructions",
                value="1. Use `/verify_code` with this code\n"
                      "2. Code expires in 15 minutes\n"
                      "3. One-time use only\n"
                      "4. Quantum-secured encryption",
                inline=False
            )
            
            if target_user != interaction.user:
                embed.add_field(
                    name="👤 Generated For",
                    value=target_user.mention,
                    inline=True
                )
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            embed.set_thumbnail(url=target_user.display_avatar.url)
            
            await interaction.followup.send(embed=embed, ephemeral=True)
            
            # Send to target user if different
            if target_user != interaction.user:
                try:
                    dm_embed = discord.Embed(
                        title="🛡️ Verification Code Generated",
                        description=f"A verification code has been generated for you in **{interaction.guild.name}**.",
                        color=0x00ff88
                    )
                    
                    dm_embed.add_field(
                        name="🔐 Your Code",
                        value=f"```{code_obj.verification_code}```",
                        inline=False
                    )
                    
                    dm_embed.add_field(
                        name="⏰ Expires",
                        value=f"<t:{int(code_obj.expires_at.timestamp())}:R>",
                        inline=False
                    )
                    
                    await target_user.send(embed=dm_embed)
                except discord.Forbidden:
                    pass  # User has DMs disabled
            
            # Log the action
            self.logger.info(
                "Verification code generated",
                guild_id=interaction.guild.id,
                user_id=target_user.id,
                generated_by=interaction.user.id,
                code_id=code_obj.code_id,
                expires_at=code_obj.expires_at
            )
            
        except Exception as e:
            self.logger.error(f"Error generating verification code: {e}")
            
            embed = discord.Embed(
                title="❌ Verification Error",
                description="An error occurred while generating your verification code. Please try again.",
                color=0xff0000
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
    
    @app_commands.command(
        name="verify_code",
        description="🔓 Verify your quantum verification code"
    )
    @app_commands.describe(
        code="The quantum verification code to verify"
    )
    async def verify_code(self, interaction: discord.Interaction, code: str):
        """Verify a quantum verification code"""
        await interaction.response.defer(ephemeral=True)
        
        try:
            # Verify the code
            is_valid, code_obj, payload = await self.bot.quantum_verification.verify_code(
                code=code.upper().strip(),
                guild_id=interaction.guild.id,
                user_id=interaction.user.id
            )
            
            if is_valid:
                # Success - code is valid
                embed = discord.Embed(
                    title="✅ Verification Successful",
                    description="Your quantum verification code has been successfully verified!",
                    color=0x00ff88
                )
                
                embed.add_field(
                    name="🛡️ Security Status",
                    value="**QUANTUM VERIFIED**",
                    inline=True
                )
                
                embed.add_field(
                    name="⚡ Verification Level",
                    value="Enterprise Grade",
                    inline=True
                )
                
                embed.add_field(
                    name="🎯 Code Usage",
                    value=f"{code_obj.usage_count}/{code_obj.max_usage}",
                    inline=True
                )
                
                # Add verified role if configured
                guild_settings = await self.get_guild_settings(interaction.guild.id)
                if guild_settings and guild_settings.get('verified_role_id'):
                    try:
                        verified_role = interaction.guild.get_role(guild_settings['verified_role_id'])
                        if verified_role and verified_role not in interaction.user.roles:
                            await interaction.user.add_roles(verified_role)
                            embed.add_field(
                                name="🏷️ Role Assigned",
                                value=f"{verified_role.mention}",
                                inline=False
                            )
                    except discord.Forbidden:
                        embed.add_field(
                            name="⚠️ Role Assignment Failed",
                            value="Bot lacks permission to assign verified role.",
                            inline=False
                        )
                
                # Update user verification status in database
                await self.update_user_verification_status(
                    guild_id=interaction.guild.id,
                    user_id=interaction.user.id,
                    verified=True
                )
                
                self.logger.info(
                    "Code verified successfully",
                    guild_id=interaction.guild.id,
                    user_id=interaction.user.id,
                    code_id=code_obj.code_id
                )
                
            else:
                # Failed verification
                embed = discord.Embed(
                    title="❌ Verification Failed",
                    description="The provided verification code is invalid or expired.",
                    color=0xff0000
                )
                
                if code_obj:
                    # Provide specific failure reason
                    now = datetime.utcnow()
                    if now > code_obj.expires_at:
                        embed.add_field(
                            name="⏰ Reason",
                            value="Code has expired",
                            inline=False
                        )
                    elif code_obj.is_revoked:
                        embed.add_field(
                            name="🚫 Reason",
                            value="Code has been revoked",
                            inline=False
                        )
                    elif code_obj.usage_count >= code_obj.max_usage:
                        embed.add_field(
                            name="🔒 Reason",
                            value="Code has already been used",
                            inline=False
                        )
                else:
                    embed.add_field(
                        name="❓ Reason",
                        value="Code not found or invalid",
                        inline=False
                    )
                
                embed.add_field(
                    name="💡 What to do",
                    value="Request a new verification code with `/verify`",
                    inline=False
                )
                
                self.logger.warning(
                    "Code verification failed",
                    guild_id=interaction.guild.id,
                    user_id=interaction.user.id,
                    code=code[:4] + "*" * (len(code) - 4),
                    reason="expired" if code_obj and datetime.utcnow() > code_obj.expires_at else "invalid"
                )
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
            
        except Exception as e:
            self.logger.error(f"Error verifying code: {e}")
            
            embed = discord.Embed(
                title="❌ Verification Error",
                description="An error occurred while verifying your code. Please try again.",
                color=0xff0000
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
    
    @app_commands.command(
        name="verification_status",
        description="📊 Check verification status and statistics"
    )
    @app_commands.describe(
        user="User to check status for (admin only)"
    )
    async def verification_status(
        self, 
        interaction: discord.Interaction,
        user: Optional[discord.Member] = None
    ):
        """Check verification status and statistics"""
        await interaction.response.defer(ephemeral=True)
        
        try:
            target_user = user or interaction.user
            
            # Check permissions for checking other users
            if user and user != interaction.user:
                if not interaction.user.guild_permissions.manage_guild:
                    embed = discord.Embed(
                        title="❌ Permission Denied",
                        description="You need `Manage Server` permission to check other users' status.",
                        color=0xff0000
                    )
                    await interaction.followup.send(embed=embed, ephemeral=True)
                    return
            
            # Get active codes for user
            active_codes = await self.bot.quantum_verification.get_active_codes_for_user(
                guild_id=interaction.guild.id,
                user_id=target_user.id
            )
            
            # Get guild verification statistics
            guild_stats = await self.bot.quantum_verification.get_guild_statistics(
                guild_id=interaction.guild.id
            )
            
            # Create status embed
            embed = discord.Embed(
                title="📊 Verification Status",
                description=f"Quantum verification status for {target_user.mention}",
                color=0x00aaff
            )
            
            # User status
            user_verified = await self.get_user_verification_status(
                guild_id=interaction.guild.id,
                user_id=target_user.id
            )
            
            embed.add_field(
                name="🛡️ Verification Status",
                value="✅ **VERIFIED**" if user_verified else "❌ **NOT VERIFIED**",
                inline=True
            )
            
            embed.add_field(
                name="🔐 Active Codes",
                value=str(len(active_codes)),
                inline=True
            )
            
            embed.add_field(
                name="⚡ Security Level",
                value="**QUANTUM GRADE**",
                inline=True
            )
            
            # Active codes details
            if active_codes:
                codes_info = []
                for code in active_codes[:3]:  # Show up to 3 codes
                    expires_in = code.expires_at - datetime.utcnow()
                    expires_minutes = int(expires_in.total_seconds() / 60)
                    codes_info.append(f"• Code ending in `...{code.verification_code[-4:]}` - Expires in {expires_minutes}m")
                
                embed.add_field(
                    name="🔑 Active Codes",
                    value="\n".join(codes_info),
                    inline=False
                )
            
            # Guild statistics (admin only)
            if interaction.user.guild_permissions.manage_guild:
                embed.add_field(
                    name="📈 Guild Statistics",
                    value=f"Total Codes: {guild_stats['total_codes']}\n"
                          f"Active: {guild_stats['active_codes']}\n"
                          f"Expired: {guild_stats['expired_codes']}\n"
                          f"Revoked: {guild_stats['revoked_codes']}",
                    inline=True
                )
                
                embed.add_field(
                    name="🔧 Admin Controls",
                    value="• `/revoke_codes` - Revoke user codes\n"
                          "• `/regenerate_key` - Regenerate admin key\n"
                          "• `/verification_cleanup` - Manual cleanup",
                    inline=False
                )
            
            embed.set_thumbnail(url=target_user.display_avatar.url)
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
            
        except Exception as e:
            self.logger.error(f"Error checking verification status: {e}")
            
            embed = discord.Embed(
                title="❌ Status Error",
                description="An error occurred while checking verification status.",
                color=0xff0000
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
    
    @app_commands.command(
        name="revoke_codes",
        description="🚫 Revoke verification codes (Admin only)"
    )
    @app_commands.describe(
        user="User whose codes to revoke",
        all_codes="Revoke all codes for the user (default: True)"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def revoke_codes(
        self, 
        interaction: discord.Interaction,
        user: discord.Member,
        all_codes: bool = True
    ):
        """Revoke verification codes for a user"""
        await interaction.response.defer(ephemeral=True)
        
        try:
            if all_codes:
                # Revoke all codes for user
                revoked_count = await self.bot.quantum_verification.revoke_all_codes_for_user(
                    guild_id=interaction.guild.id,
                    user_id=user.id
                )
                
                embed = discord.Embed(
                    title="🚫 Codes Revoked",
                    description=f"Successfully revoked **{revoked_count}** verification codes for {user.mention}.",
                    color=0xffaa00
                )
                
            else:
                # Get active codes and let admin choose
                active_codes = await self.bot.quantum_verification.get_active_codes_for_user(
                    guild_id=interaction.guild.id,
                    user_id=user.id
                )
                
                if not active_codes:
                    embed = discord.Embed(
                        title="ℹ️ No Active Codes",
                        description=f"{user.mention} has no active verification codes.",
                        color=0x00aaff
                    )
                else:
                    # For now, revoke the first code (in a full implementation, you'd use a dropdown)
                    await self.bot.quantum_verification.revoke_code(active_codes[0].code_id)
                    
                    embed = discord.Embed(
                        title="🚫 Code Revoked",
                        description=f"Revoked verification code ending in `...{active_codes[0].verification_code[-4:]}` for {user.mention}.",
                        color=0xffaa00
                    )
            
            embed.add_field(
                name="🔒 Security Impact",
                value="Revoked codes cannot be used for verification.",
                inline=False
            )
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
            
            self.logger.info(
                "Verification codes revoked",
                guild_id=interaction.guild.id,
                target_user_id=user.id,
                revoked_by=interaction.user.id,
                revoked_count=revoked_count if all_codes else 1
            )
            
        except Exception as e:
            self.logger.error(f"Error revoking codes: {e}")
            
            embed = discord.Embed(
                title="❌ Revocation Error",
                description="An error occurred while revoking verification codes.",
                color=0xff0000
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
    
    @app_commands.command(
        name="regenerate_key",
        description="🔄 Regenerate quantum admin key (Admin only)"
    )
    @app_commands.default_permissions(administrator=True)
    async def regenerate_key(self, interaction: discord.Interaction):
        """Regenerate the quantum admin key for the guild"""
        await interaction.response.defer(ephemeral=True)
        
        try:
            # Confirm action
            embed = discord.Embed(
                title="⚠️ Regenerate Admin Key",
                description="This action will:\n"
                           "• Generate a new quantum admin key\n"
                           "• Revoke ALL existing verification codes\n"
                           "• Cannot be undone\n\n"
                           "Are you sure you want to continue?",
                color=0xffaa00
            )
            
            # For simplicity, we'll proceed directly (in production, use a confirmation view)
            admin_key = await self.bot.quantum_verification.regenerate_admin_key(
                guild_id=interaction.guild.id
            )
            
            embed = discord.Embed(
                title="🔄 Admin Key Regenerated",
                description="Successfully regenerated quantum admin key and revoked all existing codes.",
                color=0x00ff88
            )
            
            embed.add_field(
                name="🔐 New Admin Key",
                value=f"```{admin_key[:16]}...{admin_key[-8:]}```",
                inline=False
            )
            
            embed.add_field(
                name="🛡️ Security Notice",
                value="• All previous verification codes are now invalid\n"
                      "• Users will need to generate new codes\n"
                      "• Admin key is for internal use only",
                inline=False
            )
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
            
            self.logger.warning(
                "Admin key regenerated",
                guild_id=interaction.guild.id,
                regenerated_by=interaction.user.id
            )
            
        except Exception as e:
            self.logger.error(f"Error regenerating admin key: {e}")
            
            embed = discord.Embed(
                title="❌ Key Regeneration Error",
                description="An error occurred while regenerating the admin key.",
                color=0xff0000
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
    
    @app_commands.command(
        name="verification_cleanup",
        description="🧹 Manually cleanup expired codes (Admin only)"
    )
    @app_commands.default_permissions(manage_guild=True)
    async def verification_cleanup(self, interaction: discord.Interaction):
        """Manually cleanup expired verification codes"""
        await interaction.response.defer(ephemeral=True)
        
        try:
            cleaned_count = await self.bot.quantum_verification.cleanup_expired_codes()
            
            embed = discord.Embed(
                title="🧹 Cleanup Complete",
                description=f"Successfully cleaned up **{cleaned_count}** expired verification codes.",
                color=0x00ff88
            )
            
            embed.add_field(
                name="🔒 Cleanup Actions",
                value="• Removed expired codes\n"
                      "• Cleared old revocation records\n"
                      "• Reset rate limiting data",
                inline=False
            )
            
            embed.set_footer(
                text="©2025 QUBITGUARD Was Made With 💚 For The Discord Community",
                icon_url=self.bot.user.display_avatar.url
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
            
            self.logger.info(
                "Manual cleanup completed",
                guild_id=interaction.guild.id,
                cleaned_by=interaction.user.id,
                cleaned_count=cleaned_count
            )
            
        except Exception as e:
            self.logger.error(f"Error during cleanup: {e}")
            
            embed = discord.Embed(
                title="❌ Cleanup Error",
                description="An error occurred during the cleanup process.",
                color=0xff0000
            )
            
            await interaction.followup.send(embed=embed, ephemeral=True)
    
    # Helper methods
    async def get_guild_settings(self, guild_id: int) -> Optional[Dict[str, Any]]:
        """Get guild settings from database"""
        try:
            async with self.bot.get_db_session() as session:
                # In a real implementation, query the Guild table
                # For now, return empty dict
                return {}
        except Exception:
            return {}
    
    async def get_user_verification_status(self, guild_id: int, user_id: int) -> bool:
        """Check if user is verified in the guild"""
        try:
            async with self.bot.get_db_session() as session:
                # In a real implementation, query the GuildUser table
                # For now, return False
                return False
        except Exception:
            return False
    
    async def update_user_verification_status(self, guild_id: int, user_id: int, verified: bool):
        """Update user verification status in database"""
        try:
            async with self.bot.get_db_session() as session:
                # In a real implementation, update the GuildUser table
                pass
        except Exception as e:
            self.logger.error(f"Error updating verification status: {e}")

async def setup(bot):
    await bot.add_cog(VerificationCog(bot))

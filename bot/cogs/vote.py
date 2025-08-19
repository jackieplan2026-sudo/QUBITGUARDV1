import discord
from discord.ext import commands
from discord import app_commands
import aiohttp
import asyncio
from datetime import datetime, timedelta
import json

class Vote(commands.Cog):
    """Vote system for top.gg and bot promotion"""
    
    def __init__(self, bot):
        self.bot = bot
        self.vote_rewards = {
            "xp_boost": 100,
            "coins": 50,
            "premium_hours": 24
        }
        
    @app_commands.command(name="vote", description="🗳️ Vote for QUBITGUARD and get rewards!")
    async def vote(self, interaction: discord.Interaction):
        """Vote for the bot on top.gg and other bot lists"""
        
        embed = discord.Embed(
            title="🗳️ Vote for QUBITGUARD!",
            description=(
                "**Help us grow and get amazing rewards!**\n\n"
                "🎁 **Vote Rewards:**\n"
                f"• **+{self.vote_rewards['xp_boost']} XP Boost** for 24 hours\n"
                f"• **+{self.vote_rewards['coins']} Quantum Coins**\n" 
                f"• **{self.vote_rewards['premium_hours']}h Premium Features**\n\n"
                "🌟 **Why Vote?**\n"
                "• Supports QUBITGUARD development\n"
                "• Helps other communities discover us\n"
                "• Unlocks exclusive voter-only features\n"
                "• Shows your appreciation for our work!\n\n"
            ),
            color=0x00ffff,
            timestamp=datetime.utcnow()
        )
        
        embed.add_field(
            name="🔗 Vote Links",
            value=(
                "**[🏆 Top.gg - Primary](https://top.gg/bot/1405964066626867261/vote)**\n"
                "**[🌟 Discord Bot List](https://discordbotlist.com/bots/qubitguard/upvote)**\n"
                "**[⭐ Bots.gg](https://discord.bots.gg/bots/1405964066626867261)**\n"
                "**[🚀 Discord Boats](https://discord.boats/bot/1405964066626867261/vote)**\n\n"
                "*Vote on multiple sites for maximum rewards!*"
            ),
            inline=False
        )
        
        embed.add_field(
            name="⏰ Vote Cooldown",
            value="You can vote **every 12 hours** on each site!",
            inline=True
        )
        
        embed.add_field(
            name="🎯 Current Stats", 
            value=f"**Total Votes:** {await self.get_vote_count()}\n**This Month:** {await self.get_monthly_votes()}",
            inline=True
        )
        
        embed.set_footer(
            text=f"©2025 QUBITGUARD • Quantum-Grade Security",
            icon_url=self.bot.user.avatar.url if self.bot.user.avatar else None
        )
        
        embed.set_thumbnail(url=self.bot.user.avatar.url if self.bot.user.avatar else None)
        
        # Create vote buttons
        view = VoteView()
        
        await interaction.response.send_message(embed=embed, view=view)
    
    @app_commands.command(name="vote_check", description="🔍 Check your voting status and rewards")
    async def vote_check(self, interaction: discord.Interaction):
        """Check user's vote status and available rewards"""
        
        user_id = interaction.user.id
        vote_status = await self.check_user_votes(user_id)
        
        embed = discord.Embed(
            title=f"🗳️ Vote Status for {interaction.user.display_name}",
            color=0x00ff00 if vote_status['can_vote'] else 0xffaa00,
            timestamp=datetime.utcnow()
        )
        
        if vote_status['has_voted_today']:
            embed.description = "✅ **Thank you for voting today!**\n\nYour rewards have been credited to your account."
            
            embed.add_field(
                name="🎁 Today's Rewards",
                value=(
                    f"✅ +{self.vote_rewards['xp_boost']} XP Boost (Active)\n"
                    f"✅ +{self.vote_rewards['coins']} Quantum Coins\n"
                    f"✅ {self.vote_rewards['premium_hours']}h Premium Access"
                ),
                inline=False
            )
            
            next_vote = datetime.utcnow() + timedelta(hours=12)
            embed.add_field(
                name="⏰ Next Vote Available",
                value=f"<t:{int(next_vote.timestamp())}:R>",
                inline=True
            )
            
        else:
            embed.description = "🗳️ **You haven't voted today!**\n\nVote now to claim your rewards!"
            
            embed.add_field(
                name="🎁 Available Rewards",
                value=(
                    f"💎 +{self.vote_rewards['xp_boost']} XP Boost\n"
                    f"🪙 +{self.vote_rewards['coins']} Quantum Coins\n"
                    f"⭐ {self.vote_rewards['premium_hours']}h Premium Features"
                ),
                inline=False
            )
        
        embed.add_field(
            name="📊 Your Stats",
            value=(
                f"**Total Votes:** {vote_status['total_votes']}\n"
                f"**This Month:** {vote_status['monthly_votes']}\n"
                f"**Vote Streak:** {vote_status['streak']} days"
            ),
            inline=True
        )
        
        embed.set_footer(
            text="Use /vote to get voting links!",
            icon_url=self.bot.user.avatar.url if self.bot.user.avatar else None
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="vote_leaderboard", description="🏆 View the top voters this month")
    async def vote_leaderboard(self, interaction: discord.Interaction):
        """Show voting leaderboard"""
        
        embed = discord.Embed(
            title="🏆 Monthly Vote Leaderboard",
            description="**Top supporters of QUBITGUARD this month!**",
            color=0xffd700,
            timestamp=datetime.utcnow()
        )
        
        # Mock leaderboard data - in production this would come from database
        leaderboard = [
            {"user": "CommunityChampion", "votes": 28, "rewards": "2,800 XP"},
            {"user": "QuantumSupporter", "votes": 25, "rewards": "2,500 XP"},
            {"user": "SecurityExpert", "votes": 22, "rewards": "2,200 XP"},
            {"user": "ModeratorPro", "votes": 18, "rewards": "1,800 XP"},
            {"user": "TechEnthusiast", "votes": 15, "rewards": "1,500 XP"}
        ]
        
        leaderboard_text = ""
        medals = ["🥇", "🥈", "🥉", "🏅", "⭐"]
        
        for i, voter in enumerate(leaderboard):
            medal = medals[i] if i < len(medals) else "🔹"
            leaderboard_text += f"{medal} **{voter['user']}** - {voter['votes']} votes ({voter['rewards']})\n"
        
        embed.add_field(
            name="👑 Top Voters",
            value=leaderboard_text,
            inline=False
        )
        
        embed.add_field(
            name="🎯 How to Climb",
            value="Vote daily on all platforms to rise in the rankings!",
            inline=True
        )
        
        embed.add_field(
            name="🎁 Monthly Rewards",
            value="Top voters get exclusive roles and bonuses!",
            inline=True
        )
        
        embed.set_footer(
            text="Vote with /vote to appear on this leaderboard!",
            icon_url=self.bot.user.avatar.url if self.bot.user.avatar else None
        )
        
        await interaction.response.send_message(embed=embed)
    
    async def get_vote_count(self):
        """Get total vote count - placeholder implementation"""
        # In production, this would query the top.gg API
        return "1,247"
    
    async def get_monthly_votes(self):
        """Get monthly vote count - placeholder implementation"""
        return "342"
    
    async def check_user_votes(self, user_id):
        """Check if user has voted - placeholder implementation"""
        # In production, this would check the database and APIs
        return {
            "has_voted_today": False,
            "can_vote": True,
            "total_votes": 15,
            "monthly_votes": 8,
            "streak": 3
        }

class VoteView(discord.ui.View):
    """Interactive vote buttons"""
    
    def __init__(self):
        super().__init__(timeout=300)  # 5 minutes timeout
        
        # Add vote buttons
        self.add_item(discord.ui.Button(
            label="🏆 Vote on Top.gg",
            url="https://top.gg/bot/1405964066626867261/vote",
            style=discord.ButtonStyle.link
        ))
        
        self.add_item(discord.ui.Button(
            label="🌟 Discord Bot List", 
            url="https://discordbotlist.com/bots/qubitguard/upvote",
            style=discord.ButtonStyle.link
        ))
        
        self.add_item(discord.ui.Button(
            label="⭐ Bots.gg",
            url="https://discord.bots.gg/bots/1405964066626867261",
            style=discord.ButtonStyle.link
        ))
    
    @discord.ui.button(label="🔄 Check Vote Status", style=discord.ButtonStyle.secondary)
    async def check_votes(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Quick vote status check"""
        await interaction.response.send_message(
            "✅ Use `/vote_check` to see your detailed voting status and rewards!",
            ephemeral=True
        )
    
    @discord.ui.button(label="🏆 Leaderboard", style=discord.ButtonStyle.secondary) 
    async def show_leaderboard(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Show vote leaderboard"""
        await interaction.response.send_message(
            "🏆 Use `/vote_leaderboard` to see the top voters this month!",
            ephemeral=True
        )

async def setup(bot):
    await bot.add_cog(Vote(bot))

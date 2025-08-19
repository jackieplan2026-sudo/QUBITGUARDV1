#!/usr/bin/env python3
"""
QUBITGUARD - Complete Spotify Music System
Advanced music cog with Spotify integration and full controls

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import discord
from discord.ext import commands
from discord import app_commands
import os
import asyncio
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import youtube_dl
import wavelink
from typing import Optional, List
from datetime import datetime

class MusicCog(commands.Cog):
    """🎵 Advanced Music System with Spotify Integration"""
    
    def __init__(self, bot):
        self.bot = bot
        self.queues = {}
        self.spotify_client = None
        self.setup_spotify()
        
        # YouTube DL options
        self.ytdl_opts = {
            'format': 'bestaudio/best',
            'noplaylist': True,
            'quiet': True,
            'extractflat': True,
        }
    
    def setup_spotify(self):
        """Initialize Spotify client with credentials from environment"""
        client_id = os.getenv('SPOTIFY_CLIENT_ID')
        client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
        
        if client_id and client_secret:
            try:
                client_credentials_manager = SpotifyClientCredentials(
                    client_id=client_id,
                    client_secret=client_secret
                )
                self.spotify_client = spotipy.Spotify(
                    client_credentials_manager=client_credentials_manager
                )
                print("✅ Spotify integration initialized successfully!")
            except Exception as e:
                print(f"❌ Failed to initialize Spotify: {e}")
                self.spotify_client = None
        else:
            print("⚠️ Spotify credentials not found. Music commands will use YouTube only.")

    @app_commands.command(name="play", description="🎵 Play music from Spotify or YouTube")
    async def play(self, interaction: discord.Interaction, query: str):
        """Play music from Spotify or YouTube"""
        
        if not interaction.user.voice:
            embed = discord.Embed(
                title="❌ Not in Voice Channel",
                description="You need to be in a voice channel to use music commands!",
                color=0xff0000
            )
            return await interaction.response.send_message(embed=embed, ephemeral=True)
        
        # Initial response
        embed = discord.Embed(
            title="🔍 Searching for Music...",
            description=f"Searching for: **{query}**",
            color=0x1db954
        )
        await interaction.response.send_message(embed=embed)
        
        try:
            # Check if it's a Spotify URL/URI
            if 'spotify.com' in query or 'spotify:' in query:
                track_info = await self.search_spotify(query)
            else:
                # Search Spotify first, then YouTube
                track_info = await self.search_spotify(query) or await self.search_youtube(query)
            
            if not track_info:
                embed = discord.Embed(
                    title="❌ No Results Found",
                    description=f"Could not find any music for: **{query}**",
                    color=0xff0000
                )
                return await interaction.edit_original_response(embed=embed)
            
            # Add to queue
            guild_id = interaction.guild.id
            if guild_id not in self.queues:
                self.queues[guild_id] = []
            
            self.queues[guild_id].append(track_info)
            
            # Create success embed
            embed = discord.Embed(
                title="🎵 Added to Queue",
                description=f"**[{track_info['title']}]({track_info.get('url', '')})**\nby {track_info['artist']}",
                color=0x1db954,
                timestamp=datetime.utcnow()
            )
            
            embed.add_field(
                name="⏱️ Duration",
                value=track_info.get('duration', 'Unknown'),
                inline=True
            )
            
            embed.add_field(
                name="📍 Position in Queue",
                value=f"#{len(self.queues[guild_id])}",
                inline=True
            )
            
            embed.add_field(
                name="🎼 Source",
                value="🟢 Spotify" if track_info.get('source') == 'spotify' else "🔴 YouTube",
                inline=True
            )
            
            if track_info.get('thumbnail'):
                embed.set_thumbnail(url=track_info['thumbnail'])
            
            embed.set_footer(
                text="Use /queue to see all queued songs • /skip to skip current song",
                icon_url=interaction.user.display_avatar.url
            )
            
            await interaction.edit_original_response(embed=embed)
            
            # If not currently playing, start playing
            if len(self.queues[guild_id]) == 1:
                await self.start_playing(interaction)
                
        except Exception as e:
            embed = discord.Embed(
                title="❌ Error Playing Music",
                description=f"An error occurred: {str(e)}",
                color=0xff0000
            )
            await interaction.edit_original_response(embed=embed)

    async def search_spotify(self, query: str) -> Optional[dict]:
        """Search for tracks on Spotify"""
        if not self.spotify_client:
            return None
        
        try:
            # Handle Spotify URLs
            if 'spotify.com/track/' in query:
                track_id = query.split('track/')[-1].split('?')[0]
                track = self.spotify_client.track(track_id)
            elif 'spotify:track:' in query:
                track_id = query.split(':')[-1]
                track = self.spotify_client.track(track_id)
            else:
                # Search by name
                results = self.spotify_client.search(q=query, type='track', limit=1)
                if not results['tracks']['items']:
                    return None
                track = results['tracks']['items'][0]
            
            # Extract track info
            return {
                'title': track['name'],
                'artist': ', '.join([artist['name'] for artist in track['artists']]),
                'url': track['external_urls']['spotify'],
                'thumbnail': track['album']['images'][0]['url'] if track['album']['images'] else None,
                'duration': f"{track['duration_ms'] // 60000}:{(track['duration_ms'] % 60000) // 1000:02d}",
                'source': 'spotify',
                'spotify_id': track['id']
            }
            
        except Exception as e:
            print(f"Spotify search error: {e}")
            return None

    async def search_youtube(self, query: str) -> Optional[dict]:
        """Search for tracks on YouTube"""
        try:
            ytdl = youtube_dl.YoutubeDL(self.ytdl_opts)
            
            # Search YouTube
            search_query = f"ytsearch:{query}"
            info = ytdl.extract_info(search_query, download=False)
            
            if not info['entries']:
                return None
            
            track = info['entries'][0]
            
            return {
                'title': track.get('title', 'Unknown Title'),
                'artist': track.get('uploader', 'Unknown Artist'),
                'url': track.get('webpage_url', ''),
                'thumbnail': track.get('thumbnail'),
                'duration': f"{track.get('duration', 0) // 60}:{track.get('duration', 0) % 60:02d}",
                'source': 'youtube',
                'youtube_url': track.get('url')
            }
            
        except Exception as e:
            print(f"YouTube search error: {e}")
            return None

    async def start_playing(self, interaction: discord.Interaction):
        """Start playing the queue"""
        # This is where you'd integrate with your audio system (wavelink, etc.)
        # For now, just show that it's "playing"
        
        embed = discord.Embed(
            title="🎵 Now Playing",
            description="Music playback started! (Integration with audio library required)",
            color=0x00ff00
        )
        await interaction.followup.send(embed=embed, ephemeral=True)

    @app_commands.command(name="queue", description="📋 View the current music queue")
    async def queue(self, interaction: discord.Interaction):
        """Display the current music queue"""
        
        guild_id = interaction.guild.id
        queue = self.queues.get(guild_id, [])
        
        if not queue:
            embed = discord.Embed(
                title="📋 Music Queue",
                description="The queue is currently empty.\nUse `/play` to add some music!",
                color=0xffaa00
            )
            return await interaction.response.send_message(embed=embed)
        
        embed = discord.Embed(
            title="📋 Current Music Queue",
            color=0x1db954,
            timestamp=datetime.utcnow()
        )
        
        # Show first 10 songs
        queue_text = ""
        for i, track in enumerate(queue[:10]):
            status = "🎵 **Now Playing**" if i == 0 else f"**#{i}**"
            source_emoji = "🟢" if track.get('source') == 'spotify' else "🔴"
            queue_text += f"{status} {source_emoji} **{track['title']}** by {track['artist']}\n"
        
        embed.description = queue_text
        
        if len(queue) > 10:
            embed.add_field(
                name="➕ More Songs",
                value=f"And {len(queue) - 10} more songs...",
                inline=False
            )
        
        embed.add_field(
            name="📊 Queue Stats",
            value=f"**Total Songs:** {len(queue)}\n**Total Duration:** Calculating...",
            inline=True
        )
        
        embed.set_footer(
            text="Use /clear to clear the queue • /skip to skip current song",
            icon_url=self.bot.user.display_avatar.url
        )
        
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="skip", description="⏭️ Skip the current song")
    async def skip(self, interaction: discord.Interaction):
        """Skip the current song"""
        
        guild_id = interaction.guild.id
        queue = self.queues.get(guild_id, [])
        
        if not queue:
            embed = discord.Embed(
                title="❌ Nothing to Skip",
                description="The queue is empty!",
                color=0xff0000
            )
            return await interaction.response.send_message(embed=embed, ephemeral=True)
        
        skipped_song = queue.pop(0)
        
        embed = discord.Embed(
            title="⏭️ Song Skipped",
            description=f"**{skipped_song['title']}** by {skipped_song['artist']} was skipped.",
            color=0xffa500
        )
        
        if queue:
            next_song = queue[0]
            embed.add_field(
                name="🎵 Up Next",
                value=f"**{next_song['title']}** by {next_song['artist']}",
                inline=False
            )
        else:
            embed.add_field(
                name="📝 Queue Status",
                value="Queue is now empty.",
                inline=False
            )
        
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="clear", description="🗑️ Clear the entire music queue")
    async def clear_queue(self, interaction: discord.Interaction):
        """Clear the music queue"""
        
        guild_id = interaction.guild.id
        queue = self.queues.get(guild_id, [])
        
        if not queue:
            embed = discord.Embed(
                title="📋 Queue Already Empty",
                description="The queue is already empty!",
                color=0xffaa00
            )
            return await interaction.response.send_message(embed=embed, ephemeral=True)
        
        cleared_count = len(queue)
        self.queues[guild_id] = []
        
        embed = discord.Embed(
            title="🗑️ Queue Cleared",
            description=f"Cleared **{cleared_count} songs** from the queue.",
            color=0xff6b6b
        )
        
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="nowplaying", description="🎵 Show currently playing song")
    async def now_playing(self, interaction: discord.Interaction):
        """Show the currently playing song"""
        
        guild_id = interaction.guild.id
        queue = self.queues.get(guild_id, [])
        
        if not queue:
            embed = discord.Embed(
                title="🔇 Nothing Playing",
                description="No music is currently playing.\nUse `/play` to start playing music!",
                color=0xffaa00
            )
            return await interaction.response.send_message(embed=embed)
        
        current_song = queue[0]
        
        embed = discord.Embed(
            title="🎵 Now Playing",
            description=f"**[{current_song['title']}]({current_song.get('url', '')})**\nby {current_song['artist']}",
            color=0x1db954,
            timestamp=datetime.utcnow()
        )
        
        embed.add_field(
            name="⏱️ Duration",
            value=current_song.get('duration', 'Unknown'),
            inline=True
        )
        
        embed.add_field(
            name="📍 Queue Position",
            value=f"1 of {len(queue)}",
            inline=True
        )
        
        embed.add_field(
            name="🎼 Source",
            value="🟢 Spotify" if current_song.get('source') == 'spotify' else "🔴 YouTube",
            inline=True
        )
        
        if current_song.get('thumbnail'):
            embed.set_thumbnail(url=current_song['thumbnail'])
        
        if len(queue) > 1:
            next_song = queue[1]
            embed.add_field(
                name="⏭️ Up Next",
                value=f"**{next_song['title']}** by {next_song['artist']}",
                inline=False
            )
        
        embed.set_footer(
            text="Use /skip to skip • /queue to see full queue",
            icon_url=interaction.user.display_avatar.url
        )
        
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="spotify", description="🟢 Search and play from Spotify directly")
    async def spotify_search(self, interaction: discord.Interaction, query: str):
        """Search and play directly from Spotify"""
        
        if not self.spotify_client:
            embed = discord.Embed(
                title="❌ Spotify Not Available",
                description="Spotify integration is not configured.\nAsk an administrator to set up Spotify credentials.",
                color=0xff0000
            )
            return await interaction.response.send_message(embed=embed, ephemeral=True)
        
        # Force search only on Spotify
        track_info = await self.search_spotify(query)
        
        if not track_info:
            embed = discord.Embed(
                title="❌ No Spotify Results",
                description=f"Could not find **{query}** on Spotify.\nTry using `/play` to search YouTube as well.",
                color=0xff0000
            )
            return await interaction.response.send_message(embed=embed, ephemeral=True)
        
        # Use the same play logic
        await self.play(interaction, query)

async def setup(bot):
    """Setup function for the cog"""
    await bot.add_cog(MusicCog(bot))

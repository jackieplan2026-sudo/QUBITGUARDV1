# 🌟 QUBITGUARD Dashboard Setup Guide

**©2025 QUBITGUARD Was Made With 💚 For The Discord Community**

---

## 📋 Table of Contents

1. [🚀 Quick Start](#-quick-start)
2. [🔧 Environment Configuration](#-environment-configuration)
3. [🔐 Discord OAuth2 Setup](#-discord-oauth2-setup)
4. [🎵 Spotify Integration Setup](#-spotify-integration-setup)
5. [🗳️ Top.gg Voting System](#️-topgg-voting-system)
6. [🌐 Accessing the Dashboard](#-accessing-the-dashboard)
7. [⚡ Command Sync](#-command-sync)
8. [🔍 Troubleshooting](#-troubleshooting)
9. [🎨 Dashboard Features](#-dashboard-features)

---

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ installed
- Python 3.8+ installed
- Discord Bot with proper intents enabled

### 1. Install Dashboard Dependencies
```bash
cd dashboard
npm install
```

### 2. Configure Environment Variables
Copy `.env.example` to `.env` and fill in your values:
```bash
cp .env.example .env
```

### 3. Start the Dashboard
```bash
npm run dev
```

Dashboard will be available at: **http://localhost:3000**

---

## 🔧 Environment Configuration

Edit your `.env` file with these required values:

```env
# Discord Bot Configuration
DISCORD_BOT_TOKEN=your_bot_token_here
DISCORD_CLIENT_ID=your_client_id_here
DISCORD_CLIENT_SECRET=your_client_secret_here
BOT_OWNER_ID=your_discord_user_id

# Web Dashboard Configuration
NEXTAUTH_SECRET=your_random_32_char_secret
NEXTAUTH_URL=http://localhost:3000

# Spotify Integration (for music commands)
SPOTIFY_CLIENT_ID=your_spotify_client_id
SPOTIFY_CLIENT_SECRET=your_spotify_client_secret

# Database
DATABASE_URL=sqlite:///data/qubitguard.db

# Optional: Redis (for caching)
REDIS_URL=redis://localhost:6379
```

---

## 🔐 Discord OAuth2 Setup

### Step 1: Discord Developer Portal
1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Select your QUBITGUARD application
3. Go to **OAuth2 > General**

### Step 2: Add Redirect URIs
Add these redirect URLs:
```
http://localhost:3000/api/auth/callback/discord
https://yourdomain.com/api/auth/callback/discord (for production)
```

### Step 3: Set Scopes
In OAuth2 > URL Generator, select:
- ✅ `identify`
- ✅ `email`
- ✅ `guilds`

### Step 4: Get Your Credentials
- **Client ID**: Found in OAuth2 > General
- **Client Secret**: Click "Reset Secret" to generate new one

### Step 5: Update .env File
```env
DISCORD_CLIENT_ID=your_client_id_here
DISCORD_CLIENT_SECRET=your_client_secret_here
NEXTAUTH_SECRET=generate_random_32_character_string
NEXTAUTH_URL=http://localhost:3000
```

---

## 🎵 Spotify Integration Setup

### Step 1: Spotify Developer Dashboard
1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Click **"Create App"**

### Step 2: App Configuration
Fill out the form:
- **App Name**: `QUBITGUARD Music Bot`
- **App Description**: `Quantum-Grade Discord Music Bot`
- **Website**: `https://github.com/yourusername/qubitguard` (optional)

### Step 3: Redirect URIs ⚠️ **IMPORTANT**
Add these exact redirect URIs (case sensitive):
```
http://localhost:3000/api/spotify/callback
https://yourdomain.com/api/spotify/callback (for production)
```

### Step 4: API Settings
- **APIs Used**: ✅ Web API
- **Commercial Use**: No (unless you're monetizing)
- **Target Audience**: 18+

### Step 5: Get Your Credentials
After creating the app:
1. Click on your app name
2. Go to **Settings**
3. Copy your:
   - **Client ID**
   - **Client Secret** (click "View client secret")

### Step 6: Update Your .env File
```env
SPOTIFY_CLIENT_ID=your_spotify_client_id_here
SPOTIFY_CLIENT_SECRET=your_spotify_client_secret_here
```

---

## 🗳️ Top.gg Voting System

### Current Status: ✅ **FULLY WORKING**

Your voting system is already configured with these commands:
- `/vote` - Display voting links and rewards
- `/vote_check` - Check user voting status
- `/vote_leaderboard` - Monthly voting rankings

### Voting Platforms Integrated:
- **Top.gg** (Primary)
- **Discord Bot List**
- **Bots.gg**
- **Discord Boats**

### Rewards System:
- 🎁 **+100 XP Boost** for 24 hours
- 🪙 **+50 Quantum Coins**
- ⭐ **24h Premium Features**

---

## 🌐 Accessing the Dashboard

### 1. Start the Dashboard
```bash
cd dashboard
npm run dev
```

### 2. Access URLs
- **Main Dashboard**: http://localhost:3000
- **Login Page**: http://localhost:3000/auth/signin
- **Preview**: Open `preview.html` in your browser for demo

### 3. Authentication Flow
1. Click "Login with Discord" on the dashboard
2. Authorize QUBITGUARD to access your Discord account
3. Redirected to the main dashboard
4. Access real-time server management features

### 4. Dashboard Features Available:
- 🛡️ **Real-time Bot Status**
- 🚨 **Emergency Lockdown Controls**
- 📊 **Live Server Analytics**
- 👥 **Member Management**
- 🎵 **Music Queue Control**
- 📺 **Channel Management**
- 👑 **Role Management**
- 📈 **Statistics Dashboard**

---

## ⚡ Command Sync

If your Discord commands aren't showing up:

### Method 1: Automatic Sync Script
```bash
cd C:\Users\GamerJingles#5678757\QUBITGUARD
python sync_commands.py
```

### Method 2: Manual Bot Restart
1. Stop your bot
2. Start it again
3. Commands sync automatically on startup

### Method 3: Force Refresh (Instant)
1. Kick the bot from your server
2. Re-add it with proper permissions
3. Commands appear immediately

### Required Bot Permissions:
- ✅ `applications.commands` (in OAuth2 scopes)
- ✅ Administrator or specific permissions per command

---

## 🔍 Troubleshooting

### Dashboard Won't Start
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### OAuth2 Login Fails
1. Check redirect URIs match exactly
2. Verify CLIENT_ID and CLIENT_SECRET
3. Ensure NEXTAUTH_SECRET is set (32+ characters)
4. Check NEXTAUTH_URL matches your domain

### Spotify Commands Not Working
1. Verify SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET
2. Check redirect URIs in Spotify Dashboard
3. Ensure Web API is enabled for your Spotify app
4. Restart bot after adding credentials

### Commands Not Appearing in Discord
1. Run the sync script: `python sync_commands.py`
2. Check bot has `applications.commands` scope
3. Ensure privileged intents are enabled
4. Wait up to 1 hour for global sync, or kick/re-add bot

### Database Errors
```bash
# Reset database (will lose data)
rm data/qubitguard.db
# Restart bot to recreate tables
```

---

## 🎨 Dashboard Features

### 🔥 **Real-Time Features**
- **Live Bot Status**: Online/Offline monitoring
- **Server Metrics**: Member count, channel activity
- **Command Usage**: Real-time command statistics
- **Moderation Actions**: Live moderation log

### 🛡️ **Security Controls**
- **Emergency Lockdown**: Instant server lockdown
- **Channel Management**: Lock/unlock channels
- **Role Management**: Assign/remove roles
- **Ban/Kick Controls**: Advanced moderation tools

### 🎵 **Music Controls**
- **Queue Management**: View and control music queue
- **Spotify Integration**: Search and play Spotify tracks
- **Volume Control**: Adjust bot volume
- **Skip/Pause/Stop**: Full playback control

### 📊 **Analytics Dashboard**
- **Usage Statistics**: Command usage analytics
- **Member Analytics**: Join/leave patterns
- **Activity Heatmaps**: Server activity visualization
- **Growth Metrics**: Server growth tracking

### 🎨 **Visual Features**
- **Northern Lights Background**: Animated aurora effects
- **Glass Morphism UI**: Modern glassmorphism design
- **Quantum Glow Effects**: Cyber-themed visual effects
- **Responsive Design**: Works on mobile and desktop

---

## 📞 Support

### 🐛 **Issues?**
1. Check this guide thoroughly
2. Verify all environment variables
3. Ensure proper Discord/Spotify app configuration
4. Try the sync script for command issues

### ✅ **Everything Working?**
Your QUBITGUARD dashboard should now be fully operational with:
- ✅ Discord OAuth2 login
- ✅ Real-time server management  
- ✅ Spotify music integration
- ✅ Top.gg voting system
- ✅ Complete command suite

---

**©2025 QUBITGUARD Was Made With 💚 For The Discord Community**

*Protecting Communities with Quantum Precision* 🛡️

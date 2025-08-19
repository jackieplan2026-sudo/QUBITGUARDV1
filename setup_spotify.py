#!/usr/bin/env python3
"""
QUBITGUARD Spotify Setup Script
Easily configure Spotify integration for your music bot

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import os
import sys
from pathlib import Path

def setup_spotify_credentials():
    """Interactive setup for Spotify credentials"""
    
    print("🎵 QUBITGUARD Spotify Integration Setup")
    print("=" * 50)
    
    # Get current .env file path
    env_path = Path(__file__).parent / '.env'
    
    if not env_path.exists():
        print("❌ .env file not found!")
        print("Please copy .env.example to .env first:")
        print("   cp .env.example .env")
        return False
    
    print("✅ Found .env file")
    print("\nTo get your Spotify credentials:")
    print("1. Go to https://developer.spotify.com/dashboard")
    print("2. Click 'Create App'")
    print("3. Fill in the app details:")
    print("   - App Name: QUBITGUARD Music Bot")
    print("   - Description: Quantum-Grade Discord Music Bot")
    print("4. Add redirect URI: http://localhost:3000/api/spotify/callback")
    print("5. Copy your Client ID and Client Secret")
    
    print("\n" + "="*50)
    
    # Get user input
    client_id = input("Enter your Spotify Client ID: ").strip()
    if not client_id:
        print("❌ Client ID cannot be empty!")
        return False
    
    client_secret = input("Enter your Spotify Client Secret: ").strip()
    if not client_secret:
        print("❌ Client Secret cannot be empty!")
        return False
    
    # Read existing .env content
    try:
        with open(env_path, 'r') as f:
            lines = f.readlines()
    except Exception as e:
        print(f"❌ Error reading .env file: {e}")
        return False
    
    # Update or add Spotify credentials
    updated_lines = []
    client_id_updated = False
    client_secret_updated = False
    
    for line in lines:
        if line.startswith('SPOTIFY_CLIENT_ID='):
            updated_lines.append(f'SPOTIFY_CLIENT_ID={client_id}\n')
            client_id_updated = True
        elif line.startswith('SPOTIFY_CLIENT_SECRET='):
            updated_lines.append(f'SPOTIFY_CLIENT_SECRET={client_secret}\n')
            client_secret_updated = True
        else:
            updated_lines.append(line)
    
    # Add credentials if they weren't found in the file
    if not client_id_updated:
        updated_lines.append(f'SPOTIFY_CLIENT_ID={client_id}\n')
    if not client_secret_updated:
        updated_lines.append(f'SPOTIFY_CLIENT_SECRET={client_secret}\n')
    
    # Write updated content back to .env
    try:
        with open(env_path, 'w') as f:
            f.writelines(updated_lines)
        
        print("\n✅ Spotify credentials added to .env file!")
        print("\n🎉 Setup Complete!")
        print("\nNext steps:")
        print("1. Restart your bot to load the new credentials")
        print("2. Use /play to test Spotify integration")
        print("3. Use /spotify to search Spotify directly")
        
        return True
        
    except Exception as e:
        print(f"❌ Error writing to .env file: {e}")
        return False

def update_music_cog():
    """Replace the existing music cog with the new Spotify-enabled version"""
    
    source_path = Path(__file__).parent / 'spotify_music_system.py'
    target_path = Path(__file__).parent / 'bot' / 'cogs' / 'music.py'
    
    if not source_path.exists():
        print("❌ Spotify music system file not found!")
        return False
    
    try:
        # Backup existing music.py
        if target_path.exists():
            backup_path = target_path.with_suffix('.py.backup')
            target_path.rename(backup_path)
            print(f"✅ Backed up existing music.py to {backup_path}")
        
        # Copy new music system
        import shutil
        shutil.copy2(source_path, target_path)
        print("✅ Updated music.py with Spotify integration!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error updating music cog: {e}")
        return False

def main():
    """Main setup function"""
    
    print("🚀 QUBITGUARD Spotify Integration Setup")
    print("This script will help you set up Spotify integration for your music bot.\n")
    
    # Step 1: Update music cog
    print("Step 1: Updating music system...")
    if not update_music_cog():
        print("❌ Failed to update music system!")
        return
    
    # Step 2: Configure credentials
    print("\nStep 2: Configuring Spotify credentials...")
    if not setup_spotify_credentials():
        print("❌ Failed to set up credentials!")
        return
    
    print("\n🎉 Spotify integration setup complete!")
    print("\nYour bot now has these music commands:")
    print("• /play <query> - Play from Spotify or YouTube")
    print("• /spotify <query> - Play from Spotify only")
    print("• /queue - View music queue")
    print("• /skip - Skip current song")
    print("• /clear - Clear queue")
    print("• /nowplaying - Show current song")
    
    print("\n⚠️ Important: Restart your bot to load the changes!")

if __name__ == "__main__":
    main()

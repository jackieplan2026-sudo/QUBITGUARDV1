#!/usr/bin/env python3
"""
QUBITGUARD Package Creator
Create a downloadable ZIP package of the complete bot system

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import os
import zipfile
import shutil
from pathlib import Path
from datetime import datetime

def create_qubitguard_package():
    """Create a complete QUBITGUARD package for download"""
    
    # Get current directory
    base_dir = Path(__file__).parent
    
    # Create package directory
    package_name = f"QUBITGUARD_v1.0.0_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    package_dir = base_dir / package_name
    
    # Create ZIP filename
    zip_filename = f"{package_name}.zip"
    zip_path = base_dir / zip_filename
    
    print("🚀 Creating QUBITGUARD Package...")
    print(f"📦 Package: {package_name}")
    print(f"📁 Output: {zip_filename}")
    
    try:
        # Create ZIP file
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            
            # Add all project files
            files_to_include = [
                # Root files
                'start.py',
                'requirements.txt',
                'README.md',
                '.env.example',
                
                # Bot files
                'bot/main.py',
                'bot/__init__.py',
                'bot/cogs/__init__.py',
                'bot/cogs/verification.py',
                'bot/cogs/moderation.py',
                'bot/cogs/advanced_security.py',
                'bot/cogs/developer.py',
                'bot/cogs/music.py',
                'bot/cogs/analytics.py',
                'bot/cogs/settings.py',
                'bot/cogs/security.py',
                'bot/cogs/embed_builder.py',
                
                # Shared modules
                'shared/__init__.py',
                'shared/quantum_crypto.py',
                'shared/database.py',
                'shared/config.py',
                'shared/logger.py',
                'shared/status_monitor.py',
                
                # Dashboard files
                'dashboard/package.json',
                'dashboard/next.config.js',
                'dashboard/tailwind.config.js',
                'dashboard/styles/globals.css',
            ]
            
            # Add files to ZIP
            for file_path in files_to_include:
                full_path = base_dir / file_path
                if full_path.exists():
                    zipf.write(full_path, file_path)
                    print(f"✅ Added: {file_path}")
                else:
                    print(f"⚠️  Missing: {file_path}")
            
            # Add directories (empty ones)
            dirs_to_create = [
                'config/',
                'data/',
                'logs/',
                'dashboard/app/',
                'dashboard/components/',
                'dashboard/lib/',
                'dashboard/public/',
            ]
            
            for dir_path in dirs_to_create:
                zipf.writestr(dir_path, '')
                print(f"📁 Created directory: {dir_path}")
            
            # Add setup instructions
            setup_instructions = """
# QUBITGUARD Setup Instructions

## Quick Start (Windows)

1. **Extract Files**
   - Extract this ZIP to a folder like `C:\\QUBITGUARD`

2. **Install Python 3.11+**
   - Download from https://python.org
   - Make sure to check "Add Python to PATH"

3. **Install Node.js 18+**
   - Download from https://nodejs.org
   - This is needed for the web dashboard

4. **Configure Bot**
   - Copy `.env.example` to `.env`
   - Edit `.env` with your Discord bot credentials:
     ```
     DISCORD_BOT_TOKEN=your_bot_token_here
     DISCORD_CLIENT_ID=your_client_id_here
     DISCORD_CLIENT_SECRET=your_client_secret_here
     BOT_OWNER_ID=1105878515599036416
     ```

5. **Launch QUBITGUARD**
   ```bash
   python start.py
   ```
   
   This single command will:
   ✅ Install all dependencies automatically
   ✅ Start the Discord bot
   ✅ Launch the web dashboard at http://localhost:3000
   ✅ Monitor all services

## Features Included

### ⚡ 100+ Enterprise Commands
- **Quantum Verification System** (15-minute expiring codes)
- **Advanced Moderation** (25+ commands for large communities)  
- **Security Features** (50+ commands for protection)
- **Developer Controls** (25+ owner-only commands)

### 🛡️ Security Features
- Anti-raid protection with lockdown
- Anti-spam and automod systems
- Comprehensive user management
- Mass moderation tools
- Real-time audit logging

### 🎨 Web Dashboard
- Northern Lights animated theme
- Baby-blue glowing sidebar
- Real-time status monitoring
- Full bot configuration
- Discord OAuth2 login

### 👤 Developer Access
- Restricted to Discord ID: 1105878515599036416
- System monitoring and control
- Error tracking and debugging
- Code evaluation and testing
- Maintenance mode controls

## Support & Documentation

- **Commands**: Use `/help` in Discord for command list
- **Dashboard**: http://localhost:3000 after startup
- **Status**: Real-time monitoring with fading indicators
- **Compliance**: Built following Discord ToS

## Copyright

©2025 QUBITGUARD Was Made With 💚 For The Discord Community

---
**QUBITGUARD** - Protecting Communities with Quantum Precision 🛡️✨
            """
            
            zipf.writestr('SETUP_INSTRUCTIONS.txt', setup_instructions)
            print("📝 Added: SETUP_INSTRUCTIONS.txt")
            
            # Add command list
            command_list = """
# QUBITGUARD Command Reference

## 🛡️ Quantum Verification (8 commands)
/verify                    - Generate quantum verification code
/verify_code              - Verify quantum code
/verification_status      - Check verification status  
/revoke_codes            - Revoke user codes (Admin)
/regenerate_key          - Regenerate quantum key (Admin)
/verification_cleanup    - Cleanup expired codes (Admin)

## 👮 Enterprise Moderation (25+ commands)
/ban                     - Ban user with advanced options
/unban                   - Unban user by ID
/kick                    - Kick user from server
/mute                    - Timeout/mute user
/unmute                  - Remove user timeout
/warn                    - Issue warning to user
/mass_ban               - Mass ban multiple users (Admin)
/purge                  - Delete messages with filters
/userinfo               - Detailed user information
/warnings               - View user warning history
/slowmode               - Set channel slowmode
/nickname               - Change user nickname
/role_add               - Add role to user
/role_remove            - Remove role from user

## 🔒 Advanced Security (50+ commands)
/antiraid               - Configure anti-raid protection
/lockdown               - Emergency server lockdown
/unlock                 - Remove server lockdown
/antispam              - Configure anti-spam protection
/automod               - Configure automatic moderation
/backup_create         - Create server backup
/server_stats          - Comprehensive server statistics
/welcome_setup         - Setup welcome system  
/autorole_setup        - Setup auto-role system
/prefix_set            - Set custom bot prefix
/audit_channel         - Set audit log channel
/level_system          - Configure leveling system
/custom_command        - Create custom command
/channel_clone         - Clone a channel
/embed_send            - Send custom embed

## 🛠️ Developer Controls (25+ commands - Owner Only)
/dev_shutdown          - Shutdown bot
/dev_restart           - Restart bot  
/dev_maintenance       - Toggle maintenance mode
/dev_debug             - Toggle debug mode
/dev_status            - System status dashboard
/dev_errors            - View recent errors
/dev_clear_errors      - Clear error logs
/dev_reload_cog        - Reload specific cog
/dev_list_cogs         - List all loaded cogs
/dev_guild_info        - Detailed guild information
/dev_command_stats     - Command usage statistics
/dev_eval              - Evaluate Python code
/dev_sync              - Sync application commands

## 🎵 Music System (Coming Soon)
/play                  - Play music from multiple platforms
/queue                 - Show music queue
/skip                  - Skip current song
/volume                - Adjust volume
/24/7                  - 24/7 playback mode

## 📊 Analytics (Coming Soon)
/analytics             - Server analytics dashboard
/audit_logs            - View detailed logs
/user_stats            - User engagement stats

## ⚙️ Settings & Customization
/settings              - Server configuration
/embed_builder         - Visual embed creator
/reaction_roles        - Setup reaction roles
/social_alerts         - Twitch/YouTube alerts

---
Total: 100+ Enterprise-Grade Commands

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
            """
            
            zipf.writestr('COMMAND_REFERENCE.txt', command_list)
            print("📋 Added: COMMAND_REFERENCE.txt")
        
        print(f"\n🎉 Package created successfully!")
        print(f"📦 File: {zip_filename}")
        print(f"📏 Size: {os.path.getsize(zip_path) / 1024 / 1024:.1f} MB")
        
        # Show package contents
        print(f"\n📁 Package Contents:")
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            file_count = len(zipf.namelist())
            print(f"   📄 Files: {file_count}")
            print(f"   🛡️ Bot Files: {len([f for f in zipf.namelist() if f.startswith('bot/')])}")
            print(f"   🌐 Dashboard Files: {len([f for f in zipf.namelist() if f.startswith('dashboard/')])}")
            print(f"   🔧 Shared Modules: {len([f for f in zipf.namelist() if f.startswith('shared/')])}")
        
        print(f"\n✅ QUBITGUARD package ready for download!")
        print(f"📍 Location: {zip_path}")
        
        return str(zip_path)
        
    except Exception as e:
        print(f"❌ Error creating package: {e}")
        return None

if __name__ == "__main__":
    create_qubitguard_package()

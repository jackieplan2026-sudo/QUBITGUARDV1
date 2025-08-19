#!/usr/bin/env python3
"""
QUBITGUARD Deployment Preparation Script
Prepares your project for deployment to production

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import os
import subprocess
import sys
from pathlib import Path
import json

def prepare_deployment():
    """Prepare QUBITGUARD for production deployment"""
    
    print("🚀 QUBITGUARD Deployment Preparation")
    print("=" * 50)
    
    project_root = Path(__file__).parent
    dashboard_dir = project_root / "dashboard"
    
    # Step 1: Check if git is initialized
    print("\n📁 Step 1: Checking Git repository...")
    if not (project_root / ".git").exists():
        print("⚠️  Git not initialized. Initializing...")
        try:
            subprocess.run(["git", "init"], cwd=project_root, check=True)
            print("✅ Git initialized")
        except subprocess.CalledProcessError:
            print("❌ Failed to initialize git. Install git first!")
            return False
    else:
        print("✅ Git repository found")
    
    # Step 2: Create .gitignore if it doesn't exist
    gitignore_path = project_root / ".gitignore"
    if not gitignore_path.exists():
        print("\n📝 Creating .gitignore file...")
        gitignore_content = """
# Dependencies
node_modules/
__pycache__/
*.pyc
*.pyo
*.pyd

# Environment variables
.env
.env.local
.env.production.local

# Next.js
.next/
out/
build/

# Database
*.db
*.sqlite
data/

# Logs
logs/
*.log

# OS
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
*.swp
*.swo

# Certificates
certs/
*.pem
*.key
*.crt

# Temporary files
temp/
tmp/
"""
        gitignore_path.write_text(gitignore_content.strip())
        print("✅ .gitignore created")
    
    # Step 3: Test dashboard build
    print("\n🔧 Step 2: Testing dashboard build...")
    if dashboard_dir.exists():
        try:
            print("📦 Installing dependencies...")
            subprocess.run(["npm", "install"], cwd=dashboard_dir, check=True, 
                          capture_output=True, text=True)
            
            print("🏗️  Testing build...")
            result = subprocess.run(["npm", "run", "build"], cwd=dashboard_dir, 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Dashboard build successful")
            else:
                print(f"❌ Build failed: {result.stderr}")
                return False
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Build process failed: {e}")
            return False
    else:
        print("❌ Dashboard directory not found!")
        return False
    
    # Step 4: Create production environment template
    print("\n⚙️  Step 3: Creating production environment template...")
    env_prod_path = project_root / ".env.production.example"
    env_prod_content = """# QUBITGUARD Production Environment Variables

# Discord OAuth (REQUIRED)
DISCORD_CLIENT_ID=1405964066626867261
DISCORD_CLIENT_SECRET=your_discord_client_secret_here

# NextAuth Configuration (REQUIRED)
NEXTAUTH_SECRET=generate_random_32_character_secret_key_here
NEXTAUTH_URL=https://yourdomain.com

# Spotify Integration (REQUIRED for music features)
SPOTIFY_CLIENT_ID=d0a13251197049a88eedaa94d8796780
SPOTIFY_CLIENT_SECRET=your_spotify_client_secret_here

# Database (Optional - defaults to SQLite)
DATABASE_URL=postgresql://user:password@host:port/database

# Analytics (Optional)
GOOGLE_ANALYTICS_ID=G-XXXXXXXXXX
"""
    env_prod_path.write_text(env_prod_content)
    print("✅ Production environment template created")
    
    # Step 5: Create README for deployment
    print("\n📚 Step 4: Creating deployment README...")
    readme_path = project_root / "README_DEPLOYMENT.md"
    readme_content = """# QUBITGUARD Deployment Guide

## Quick Deploy to Vercel (Recommended)

1. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "🚀 Ready for deployment"
   git push origin main
   ```

2. **Deploy to Vercel:**
   - Go to [vercel.com](https://vercel.com)
   - Import your GitHub repository
   - Set root directory to `dashboard`
   - Add environment variables from `.env.production.example`

3. **Add Custom Domain:**
   - Buy domain (qubitguard.gg)
   - Add to Vercel project settings
   - Configure DNS records as shown

## Environment Variables for Production

Copy these to your Vercel/Railway dashboard:

```env
DISCORD_CLIENT_ID=1405964066626867261
DISCORD_CLIENT_SECRET=your_secret_here
NEXTAUTH_SECRET=your_32_char_secret_here
NEXTAUTH_URL=https://yourdomain.com
SPOTIFY_CLIENT_ID=d0a13251197049a88eedaa94d8796780
SPOTIFY_CLIENT_SECRET=your_spotify_secret_here
```

## Post-Deployment Steps

1. Update Discord OAuth redirect URI to your domain
2. Update Spotify OAuth redirect URI to your domain
3. Test login and music features
4. Monitor deployment for any issues

---
©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""
    readme_path.write_text(readme_content)
    print("✅ Deployment README created")
    
    # Step 6: Check current git status
    print("\n📊 Step 5: Checking project status...")
    try:
        # Check git status
        result = subprocess.run(["git", "status", "--porcelain"], 
                              cwd=project_root, capture_output=True, text=True)
        
        if result.stdout.strip():
            print("📝 Uncommitted changes found:")
            print(result.stdout)
            
            # Ask user if they want to commit
            commit = input("\n🤔 Do you want to commit these changes? (y/n): ").lower()
            if commit == 'y':
                subprocess.run(["git", "add", "."], cwd=project_root, check=True)
                subprocess.run(["git", "commit", "-m", "🚀 Prepared for deployment"], 
                             cwd=project_root, check=True)
                print("✅ Changes committed")
        else:
            print("✅ No uncommitted changes")
            
    except subprocess.CalledProcessError:
        print("⚠️  Could not check git status")
    
    print("\n🎉 Deployment Preparation Complete!")
    print("\n📋 Next Steps:")
    print("1. 📚 Read DEPLOYMENT_GUIDE.md for full instructions")
    print("2. 🐙 Push your code to GitHub")
    print("3. 🌐 Deploy to Vercel or Railway")
    print("4. 🎯 Buy your domain (qubitguard.gg)")
    print("5. 🔗 Configure DNS and OAuth redirects")
    
    print(f"\n💡 Quick Start:")
    print(f"   git remote add origin https://github.com/yourusername/qubitguard.git")
    print(f"   git push -u origin main")
    
    return True

if __name__ == "__main__":
    success = prepare_deployment()
    if not success:
        print("\n❌ Deployment preparation failed!")
        sys.exit(1)
    else:
        print("\n✅ Ready for deployment!")

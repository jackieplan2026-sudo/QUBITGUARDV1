# 🌐 QUBITGUARD Website Deployment Guide

**Get Your Dashboard Live at https://www.qubitguard.gg**

**©2025 QUBITGUARD Was Made With 💚 For The Discord Community**

---

## 📋 Table of Contents

1. [🏗️ Deployment Options](#️-deployment-options)
2. [💎 Recommended: Vercel (Free & Easy)](#-recommended-vercel-free--easy)
3. [🚀 Alternative: Railway (Also Free)](#-alternative-railway-also-free)
4. [🌍 Custom Domain Setup](#-custom-domain-setup)
5. [🔐 HTTPS & SSL Setup](#-https--ssl-setup)
6. [⚙️ Environment Variables](#️-environment-variables)
7. [🔄 Continuous Deployment](#-continuous-deployment)

---

## 🏗️ Deployment Options

### ✅ **Best Options for QUBITGUARD:**

| Platform | Cost | Difficulty | Features |
|----------|------|------------|----------|
| **Vercel** | ⭐ Free | 🟢 Easy | Auto HTTPS, Custom domains, CDN |
| **Railway** | ⭐ Free | 🟢 Easy | Database hosting, Auto deploy |
| **Netlify** | ⭐ Free | 🟢 Easy | Static hosting, Forms |
| **DigitalOcean** | 💰 $5/month | 🟡 Medium | Full control, VPS |
| **AWS/Heroku** | 💰 Paid | 🔴 Hard | Enterprise features |

---

## 💎 Recommended: Vercel (Free & Easy)

### **Step 1: Prepare Your Code**

1. **Create a GitHub Repository**
   ```bash
   # Initialize git in your project
   cd C:\Users\GamerJingles#5678757\QUBITGUARD
   git init
   git add .
   git commit -m "🚀 Initial QUBITGUARD deployment"
   
   # Create repository on GitHub.com
   # Then push your code:
   git remote add origin https://github.com/yourusername/qubitguard.git
   git branch -M main
   git push -u origin main
   ```

2. **Prepare Dashboard for Production**
   ```bash
   cd dashboard
   npm run build  # Test build locally
   ```

### **Step 2: Deploy to Vercel**

1. **Sign up at [vercel.com](https://vercel.com)**
2. **Connect your GitHub account**
3. **Import your repository**
4. **Configure project:**
   - **Framework Preset**: Next.js
   - **Root Directory**: `dashboard`
   - **Build Command**: `npm run build`
   - **Output Directory**: `.next`

### **Step 3: Configure Environment Variables**

In Vercel dashboard, add these environment variables:

```env
DISCORD_CLIENT_ID=1405964066626867261
DISCORD_CLIENT_SECRET=NfXU_R38PEuxEg2hWD3CutmwYUWSwcQb
NEXTAUTH_SECRET=generate_random_32_character_string_here
NEXTAUTH_URL=https://your-vercel-url.vercel.app
SPOTIFY_CLIENT_ID=d0a13251197049a88eedaa94d8796780
SPOTIFY_CLIENT_SECRET=b5d7fbbc17c346faa514f48a376dfb6c
```

### **Step 4: Custom Domain Setup**

1. **Buy your domain** (qubitguard.gg) from:
   - Namecheap ($10-15/year)
   - Cloudflare ($8-12/year) 
   - GoDaddy ($12-20/year)

2. **Add domain to Vercel:**
   - Go to Vercel Project Settings → Domains
   - Add `qubitguard.gg` and `www.qubitguard.gg`
   - Copy the DNS records shown

3. **Configure DNS:**
   ```dns
   Type    Name    Value
   A       @       76.76.19.61
   CNAME   www     your-app.vercel.app
   ```

---

## 🚀 Alternative: Railway (Also Free)

### **Step 1: Deploy to Railway**

1. **Sign up at [railway.app](https://railway.app)**
2. **Connect GitHub and import your repository**
3. **Configure:**
   - **Start Command**: `cd dashboard && npm start`
   - **Build Command**: `cd dashboard && npm run build`

### **Step 2: Add Environment Variables**
Same as Vercel, but set `NEXTAUTH_URL=https://your-railway-domain.railway.app`

### **Step 3: Custom Domain**
- Go to Railway project settings
- Add custom domain: `qubitguard.gg`
- Configure DNS as provided

---

## 🌍 Custom Domain Setup

### **Domain Registrars (Recommended):**

#### 🥇 **Cloudflare (Best Value)**
- **Cost**: ~$8/year for .gg domains
- **Features**: Free SSL, DDoS protection, CDN
- **Setup**:
  1. Buy domain at [cloudflare.com](https://www.cloudflare.com/products/registrar/)
  2. Add DNS records as provided by Vercel/Railway
  3. Enable "Proxied" for security

#### 🥈 **Namecheap (Popular)**  
- **Cost**: ~$12/year for .gg domains
- **Features**: Free privacy protection
- **Setup**:
  1. Buy at [namecheap.com](https://www.namecheap.com)
  2. Go to Domain List → Manage → Advanced DNS
  3. Add DNS records

#### 🥉 **GoDaddy (Well-known)**
- **Cost**: ~$15/year for .gg domains
- **Setup**: Similar to Namecheap

### **DNS Configuration Example:**
```dns
# For Vercel deployment
Type    Name           Value                    TTL
A       @              76.76.19.61             Auto
A       www            76.76.19.61             Auto
CNAME   *              qubitguard.vercel.app   Auto

# For Railway deployment  
Type    Name           Value                    TTL
CNAME   @              your-app.railway.app    Auto
CNAME   www            your-app.railway.app    Auto
```

---

## 🔐 HTTPS & SSL Setup

### **Automatic SSL (Recommended)**
Both Vercel and Railway provide **automatic HTTPS** - no configuration needed!

### **Manual SSL (Advanced)**
If using your own server:
```bash
# Install Certbot for Let's Encrypt
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d qubitguard.gg -d www.qubitguard.gg
```

---

## ⚙️ Environment Variables

### **Production Environment Setup**

Create a `.env.production` file:
```env
# Discord OAuth
DISCORD_CLIENT_ID=1405964066626867261
DISCORD_CLIENT_SECRET=NfXU_R38PEuxEg2hWD3CutmwYUWSwcQb

# NextAuth
NEXTAUTH_SECRET=your_super_secure_random_32_character_secret_key
NEXTAUTH_URL=https://qubitguard.gg

# Spotify Integration  
SPOTIFY_CLIENT_ID=d0a13251197049a88eedaa94d8796780
SPOTIFY_CLIENT_SECRET=b5d7fbbc17c346faa514f48a376dfb6c

# Database (for production)
DATABASE_URL=postgresql://username:password@host:port/database

# Optional: Analytics
GOOGLE_ANALYTICS_ID=G-XXXXXXXXXX
```

### **Update Discord Redirect URIs**
In Discord Developer Portal, add:
```
https://qubitguard.gg/api/auth/callback/discord
```

### **Update Spotify Redirect URIs**  
In Spotify Developer Dashboard, add:
```
https://qubitguard.gg/api/spotify/callback
```

---

## 🔄 Continuous Deployment

### **Auto-Deploy Setup (Vercel)**
```json
// vercel.json
{
  "version": 2,
  "builds": [
    {
      "src": "dashboard/package.json",
      "use": "@vercel/next"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "dashboard/$1"
    }
  ],
  "env": {
    "NEXTAUTH_URL": "https://qubitguard.gg"
  }
}
```

### **GitHub Actions (Advanced)**
```yaml
# .github/workflows/deploy.yml
name: Deploy QUBITGUARD
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
```

---

## 🎯 Quick Start Deployment

### **Option 1: Vercel (5 Minutes)**
1. Push code to GitHub
2. Connect to [vercel.com](https://vercel.com)
3. Import repository → Set root to `dashboard`
4. Add environment variables
5. Deploy → Get free `your-app.vercel.app` URL
6. Buy domain and add to Vercel project

### **Option 2: Railway (5 Minutes)**
1. Push code to GitHub
2. Connect to [railway.app](https://railway.app)
3. Import repository
4. Add environment variables
5. Deploy → Get free Railway URL
6. Buy domain and add to Railway project

---

## 💰 Cost Breakdown

### **Free Tier (Perfect for Starting)**
- **Hosting**: FREE (Vercel/Railway)
- **Domain**: $8-15/year (.gg domain)
- **SSL Certificate**: FREE (automatic)
- **CDN**: FREE (included)
- **Total**: ~$10/year

### **Professional Tier**
- **Hosting**: $20/month (dedicated)
- **Domain**: $10/year
- **Database**: $5/month (managed)
- **Total**: ~$300/year

---

## 🔧 Troubleshooting

### **Common Issues:**

#### **Build Fails**
```bash
# Fix dependencies
npm install
npm run build

# Check for errors in logs
```

#### **Environment Variables Missing**
- Double-check all variables are added to hosting platform
- Ensure NEXTAUTH_URL matches your domain exactly

#### **Domain Not Working**  
- DNS changes take 24-48 hours to propagate
- Use [dns-checker.org](https://www.dns-checker.org) to verify

#### **OAuth Redirect Fails**
- Add new domain to Discord Developer Portal
- Add new domain to Spotify Developer Dashboard
- Ensure redirect URIs match exactly

---

## 🎉 Final Checklist

### **Before Going Live:**

- [ ] ✅ Code pushed to GitHub
- [ ] ✅ Deployed to Vercel/Railway  
- [ ] ✅ Environment variables added
- [ ] ✅ Domain purchased and configured
- [ ] ✅ DNS records added
- [ ] ✅ Discord OAuth redirect URI updated
- [ ] ✅ Spotify OAuth redirect URI updated
- [ ] ✅ SSL certificate active (automatic)
- [ ] ✅ Website accessible at https://qubitguard.gg
- [ ] ✅ Dashboard login working
- [ ] ✅ Bot commands synced

### **Post-Launch:**
- [ ] ✅ Monitor website performance
- [ ] ✅ Set up analytics (Google Analytics)
- [ ] ✅ Configure domain email (admin@qubitguard.gg)
- [ ] ✅ Set up monitoring/uptime alerts

---

**🎊 Congratulations! Your QUBITGUARD dashboard is now live at https://qubitguard.gg!**

**©2025 QUBITGUARD Was Made With 💚 For The Discord Community**

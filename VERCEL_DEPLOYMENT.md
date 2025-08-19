# 🚀 QUBITGUARD Vercel Deployment Guide

## 📋 Prerequisites
✅ Your project is now on GitHub (follow the drag-and-drop instructions first)

## 🌐 Deploy to Vercel - Super Easy!

### **Step 1: Sign up to Vercel**
1. Go to: https://vercel.com
2. Click "Sign up"
3. **Choose "Continue with GitHub"** (this is important!)
4. Log in with your GitHub account
5. Authorize Vercel to access your repositories

### **Step 2: Deploy Your Project**
1. Once logged in to Vercel, click **"New Project"**
2. You'll see your GitHub repositories
3. Find **"QUBITGUARD"** and click **"Import"**
4. Vercel will automatically detect it's a Next.js project
5. **Important Settings:**
   - Framework: Next.js (should be auto-detected)
   - Root Directory: `dashboard` 
   - Build Command: `npm run build`
   - Output Directory: `.next` (auto-filled)

### **Step 3: Environment Variables**
In the deployment settings, add these environment variables:

```
NEXTAUTH_URL=https://your-vercel-url.vercel.app
NEXTAUTH_SECRET=your-super-secret-key-here
NEXT_PUBLIC_SITE_URL=https://your-vercel-url.vercel.app
```

⚠️ **Important:** Replace `your-vercel-url` with your actual Vercel URL after deployment

### **Step 4: Deploy!**
1. Click **"Deploy"**
2. Wait 2-3 minutes for the build to complete
3. You'll get a URL like: `https://qubitguard-xxx.vercel.app`

### **Step 5: Custom Domain (Optional)**
If you want `https://www.qubitguard.gg`:
1. Go to your project settings in Vercel
2. Click "Domains"
3. Add your custom domain
4. Follow the DNS setup instructions

## 🔧 For Your Spotify Integration

Once deployed, update your Spotify Developer Dashboard:
- **Redirect URI:** `https://your-vercel-url.vercel.app/api/spotify/callback`

## ✅ What You'll Have

After deployment:
- 🌐 **Live Dashboard:** Your beautiful Northern Lights dashboard online
- 🔗 **Public URL:** Share your bot's dashboard with the world
- 🔄 **Auto-Deploy:** Every time you update GitHub, Vercel rebuilds
- 📱 **Mobile Friendly:** Works perfectly on all devices
- ⚡ **Fast:** Global CDN for lightning-fast loading

## 🎯 Quick Deploy Summary

1. **GitHub:** Drag & drop your QUBITGUARD folder ✅
2. **Vercel:** Sign up with GitHub → Import QUBITGUARD → Deploy ✅
3. **Live:** Your dashboard is online! ✅

## 🆘 Need Help?

If anything goes wrong:
1. Check the Vercel build logs
2. Make sure your GitHub repository is public
3. Verify the root directory is set to `dashboard`

---

**©2025 QUBITGUARD - Made With 💚 For The Discord Community**

🚀 **Ready to deploy? Let's make QUBITGUARD live!**

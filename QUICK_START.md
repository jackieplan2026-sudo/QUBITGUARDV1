# ⚡ QUBITGUARD - QUICK START 

## 🚀 **GET ONLINE IN 3 STEPS**

---

### **📋 YOU NEED 3 THINGS FROM DISCORD:**

1. **🔑 Bot Token** - Your bot's login password
2. **🆔 Client ID** - Your bot's unique number  
3. **🔐 Client Secret** - For web dashboard access

---

### **⚡ STEP 1: Get Discord Bot Credentials**

**Go to:** https://discord.com/developers/applications

1. Click **"New Application"** → Name it **"QUBITGUARD"** → **"Create"**

2. **Get Bot Token:**
   - Click **"Bot"** (sidebar) → **"Add Bot"** 
   - Click **"Copy"** under Token section
   - ✅ Enable all **Privileged Gateway Intents**

3. **Get Client ID & Secret:**
   - Click **"OAuth2" → "General"** (sidebar)
   - Copy **"CLIENT ID"** (long number)
   - Copy **"CLIENT SECRET"** (click Copy button)

4. **Create Invite Link:**
   - Click **"OAuth2" → "URL Generator"**
   - ✅ Select **"bot"** and **"applications.commands"**
   - ✅ Select **"Administrator"** permission (easiest)
   - Copy the generated URL and open in browser
   - Invite bot to your server

---

### **⚡ STEP 2: Configure Bot**

1. **Open the `.env` file in this folder**

2. **Replace these 3 lines with your actual values:**
   ```env
   DISCORD_BOT_TOKEN=paste_your_bot_token_here
   DISCORD_CLIENT_ID=paste_your_client_id_here  
   DISCORD_CLIENT_SECRET=paste_your_client_secret_here
   ```

3. **Save the file**

---

### **⚡ STEP 3: Launch Everything**

1. **Open terminal/command prompt in this folder**

2. **Run this single command:**
   ```bash
   python start.py
   ```

3. **Wait for startup messages:**
   ```
   🛡️ QUBITGUARD Starting...
   📦 Installing dependencies...
   🤖 Discord bot online!
   🌐 Dashboard running at http://localhost:3000
   ✅ All systems operational!
   ```

4. **Test in Discord:**
   - Type: `/dev_status`
   - You should see system status! 🎉

---

## ✅ **THAT'S IT!**

Your enterprise-grade Discord bot is now **ONLINE** with:

- **🛡️ 100+ Security Commands**
- **👑 Your Exclusive Developer Access**
- **🌐 Beautiful Web Dashboard** 
- **🔐 Quantum-Grade Protection**

---

## 🆘 **NEED HELP?**

- **Read the full guide:** `BOT_SETUP_GUIDE.md`
- **Problems?** Check the troubleshooting section in the guide
- **Bot won't start?** Make sure you copied the Bot Token correctly
- **No commands working?** Make sure bot has Administrator permission

---

**🛡️ QUBITGUARD - Your Personal Enterprise Discord Security Suite**

# ✅ QUBITGUARD Pre-Launch Checklist

## 🔍 **VERIFY BEFORE LAUNCHING**

Run through this checklist to ensure everything is ready:

---

### **📋 Discord Bot Setup**

- [ ] **Created Discord Application** at https://discord.com/developers/applications
- [ ] **Got Bot Token** and copied it from Bot section
- [ ] **Got Client ID** from OAuth2 > General section  
- [ ] **Got Client Secret** from OAuth2 > General section
- [ ] **Enabled Privileged Gateway Intents** (all 3 checkboxes in Bot section)
- [ ] **Generated invite URL** with Administrator permissions
- [ ] **Invited bot to your Discord server**
- [ ] **Bot appears in server member list** (will show as offline until launched)

---

### **⚙️ Configuration Files**

- [ ] **`.env` file exists** in QUBITGUARD folder
- [ ] **Bot Token is set** in `.env` file (starts with `DISCORD_BOT_TOKEN=`)
- [ ] **Client ID is set** in `.env` file (long number)
- [ ] **Client Secret is set** in `.env` file (not same as Bot Token)
- [ ] **Owner ID is correct** (`BOT_OWNER_ID=1105878515599036416`)
- [ ] **No placeholder text** left in `.env` (no "your_bot_token_here")

---

### **📁 Required Files Present**

- [ ] **`start.py`** - Main launcher script
- [ ] **`requirements.txt`** - Python dependencies  
- [ ] **`bot/main.py`** - Bot core files exist
- [ ] **`shared/`** folder - Contains crypto, database, etc.
- [ ] **`dashboard/`** folder - Contains web dashboard files

---

### **🛠️ System Requirements**

- [ ] **Python 3.8+** installed (`python --version`)
- [ ] **Node.js** installed (for dashboard) (`node --version`)
- [ ] **Internet connection** active
- [ ] **Port 3000** available (for web dashboard)
- [ ] **Administrator/elevated permissions** if needed

---

### **🔐 Security Verification**

- [ ] **Bot Token is PRIVATE** - never shared publicly
- [ ] **Client Secret is PRIVATE** - never shared publicly  
- [ ] **Your Discord User ID is correct** (1105878515599036416)
- [ ] **Bot permissions are sufficient** (Administrator recommended)

---

### **🚀 Ready to Launch?**

If ALL boxes above are checked ✅, you're ready to run:

```bash
python start.py
```

**Expected startup sequence:**
1. 📦 Installing Python dependencies...
2. 📦 Installing Node.js dependencies...
3. 🛡️ QUBITGUARD starting up...
4. 🤖 Discord bot connecting...
5. 🌐 Web dashboard starting...
6. ✅ All systems online!

---

### **🆘 Common Issues**

**❌ "Invalid Token" Error:**
- Double-check Bot Token in `.env` file
- Make sure it's the Bot Token, not Client Secret
- Ensure no extra spaces around the token

**❌ Bot stays offline:**
- Verify all Privileged Gateway Intents are enabled
- Check Bot Token is correct and not regenerated
- Wait 30 seconds for Discord connection

**❌ "Missing permissions" errors:**
- Re-invite bot with Administrator permission
- Or manually grant specific permissions needed

**❌ Dashboard won't load:**
- Check if port 3000 is in use
- Ensure Node.js is installed
- Try restarting the launcher

---

## 🎯 **QUICK TEST AFTER LAUNCH**

Once everything starts:

1. **Bot online check:** Bot should show as online in your server
2. **Command test:** Type `/dev_status` in Discord
3. **Dashboard check:** Visit http://localhost:3000 in browser
4. **Developer access:** Only you should see `/dev_` commands

---

**🛡️ If all checks pass, your QUBITGUARD enterprise security suite is ready to protect your community!**

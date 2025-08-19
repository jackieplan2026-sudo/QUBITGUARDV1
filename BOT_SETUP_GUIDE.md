# 🚀 QUBITGUARD Bot Setup Guide
## Get Your Bot Online in 10 Minutes!

---

## 📋 **WHAT YOU NEED TO GET**

You need **3 things** from Discord to make your bot work:

1. **🔑 Bot Token** - The secret key that lets your bot login
2. **🆔 Client ID** - Your bot's unique identifier  
3. **🔐 Client Secret** - For the web dashboard login

---

## 🛠️ **STEP-BY-STEP SETUP**

### **Step 1: Create Discord Application**

1. **Go to Discord Developer Portal:**
   ```
   https://discord.com/developers/applications
   ```

2. **Login with your Discord account**

3. **Click "New Application"**
   - Name: `QUBITGUARD` (or whatever you want)
   - Click "Create"

---

### **Step 2: Get Your Bot Token 🔑**

1. **In your application, click "Bot" (left sidebar)**

2. **Click "Add Bot" if you see it**

3. **Under "Token" section:**
   - Click "Copy" button
   - **SAVE THIS TOKEN!** You'll need it in Step 6

4. **IMPORTANT: Make sure these are enabled:**
   - ✅ Public Bot (so others can invite it)
   - ✅ Requires OAuth2 Code Grant (for dashboard)
   - ✅ All Privileged Gateway Intents:
     - ✅ Presence Intent
     - ✅ Server Members Intent  
     - ✅ Message Content Intent

---

### **Step 3: Get Client ID & Secret 🆔**

1. **Click "OAuth2" > "General" (left sidebar)**

2. **Copy your CLIENT ID**
   - It's a long number like: `1234567890123456789`
   - **SAVE THIS!** You'll need it in Step 6

3. **Copy your CLIENT SECRET**
   - Click "Copy" next to Client Secret
   - **SAVE THIS!** You'll need it in Step 6

---

### **Step 4: Set Bot Permissions**

1. **Go to "OAuth2" > "URL Generator"**

2. **Select SCOPES:**
   - ✅ `bot` 
   - ✅ `applications.commands`

3. **Select BOT PERMISSIONS:**
   
   **🎯 RECOMMENDED: Just check "Administrator"** (easiest option)
   
   **OR manually select these:**
   - ✅ Manage Roles
   - ✅ Manage Channels
   - ✅ Manage Guild
   - ✅ Kick Members
   - ✅ Ban Members
   - ✅ Manage Messages
   - ✅ Embed Links
   - ✅ Attach Files
   - ✅ Read Message History
   - ✅ Mention Everyone
   - ✅ Use Slash Commands
   - ✅ Connect (for music features)
   - ✅ Speak (for music features)
   - ✅ Manage Webhooks

4. **Copy the Generated URL**
   - It will look like: `https://discord.com/api/oauth2/authorize?client_id=...`

---

### **Step 5: Invite Bot to Your Server**

1. **Open the URL from Step 4 in your browser**

2. **Select your server from dropdown**

3. **Click "Authorize"**

4. **Complete captcha if prompted**

5. **Your bot should now appear in your server (but offline)**

---

### **Step 6: Configure Your Bot**

1. **Open the `.env` file in this folder**

2. **Replace the placeholder values:**

   ```env
   # Replace this with your Bot Token from Step 2
   DISCORD_BOT_TOKEN=your_actual_bot_token_here
   
   # Replace this with your Client ID from Step 3  
   DISCORD_CLIENT_ID=your_actual_client_id_here
   
   # Replace this with your Client Secret from Step 3
   DISCORD_CLIENT_SECRET=your_actual_client_secret_here
   
   # This is already set to YOUR Discord user ID - don't change!
   BOT_OWNER_ID=1105878515599036416
   ```

3. **Save the file**

---

### **Step 7: Launch Your Bot! 🚀**

1. **Open Command Prompt/Terminal in this folder**

2. **Run the launch command:**
   ```bash
   python start.py
   ```

3. **Wait for everything to start up**
   - Bot will install dependencies automatically
   - Dashboard will launch at http://localhost:3000
   - Bot will come online in your Discord server

4. **Test your bot:**
   - In Discord, type `/dev_status` 
   - You should see a system status report!

---

## 🎯 **QUICK CHECKLIST**

Make sure you have:

- [ ] Created Discord Application
- [ ] Got Bot Token and put it in `.env`
- [ ] Got Client ID and put it in `.env`  
- [ ] Got Client Secret and put it in `.env`
- [ ] Enabled all Privileged Intents in Bot settings
- [ ] Generated invite URL with proper permissions
- [ ] Invited bot to your server
- [ ] Saved the `.env` file
- [ ] Run `python start.py`

---

## 🆘 **TROUBLESHOOTING**

### **"Invalid Token" Error**
- Make sure you copied the Bot Token correctly
- Check for extra spaces in the `.env` file
- Make sure you're using the Bot Token, not Client Secret

### **"Missing Permissions" Error**  
- Go back to Step 4 and make sure you selected enough permissions
- Try using "Administrator" permission for simplicity

### **Bot appears offline**
- Check that you put the correct Bot Token in `.env`
- Make sure you enabled all Privileged Gateway Intents in Step 2
- Check the console for error messages

### **Dashboard won't load**
- Make sure you have Node.js installed
- Try running `npm install` in the dashboard folder
- Check if port 3000 is available

### **Commands not working**
- Make sure you invited the bot with `applications.commands` scope
- Try running `/dev_sync` to sync slash commands
- Wait a few minutes for Discord to update commands

---

## 🎉 **SUCCESS!**

Once your bot is online, you can:

- **Use `/dev_status`** to check system health
- **Visit `http://localhost:3000`** for the web dashboard  
- **Use any of the 100+ commands** available
- **Configure your server** with `/welcome_setup`, `/autorole_setup`, etc.

---

## 🔐 **SECURITY REMINDERS**

- **NEVER share your Bot Token** - it's like a password
- **Keep your Client Secret private** - needed for dashboard
- **Your Discord ID (1105878515599036416) gives you exclusive developer access**
- **All quantum verification codes expire in 15 minutes** for security

---

**🛡️ QUBITGUARD - Protecting Communities with Quantum Precision**

*Your enterprise-grade Discord security suite is ready to deploy!*

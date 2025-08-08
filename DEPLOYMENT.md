# 🚀 Deploy Your Telegram Bot to Cloud

Since Telegram is blocked in your region, let's deploy your bot to the cloud where it can run 24/7!

## 🌟 Recommended: Railway (Easiest)

### Step 1: Create Railway Account
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click "New Project"

### Step 2: Deploy from GitHub
1. **Create a GitHub repository** with your bot files
2. **Connect Railway to your GitHub repo**
3. **Set environment variable**:
   - Go to Variables tab
   - Add: `BOT_TOKEN=8354109775:AAGzMLGe0032TWEQJdG4-tpNlx2RMSCk6No`

### Step 3: Deploy
1. Railway will automatically detect Python
2. It will install dependencies from `requirements.txt`
3. It will run `app.py`

## 🎯 Alternative: Heroku

### Step 1: Install Heroku CLI
```bash
# Download from: https://devcenter.heroku.com/articles/heroku-cli
```

### Step 2: Deploy
```bash
# Login to Heroku
heroku login

# Create Heroku app
heroku create your-bot-name

# Set environment variable
heroku config:set BOT_TOKEN=8354109775:AAGzMLGe0032TWEQJdG4-tpNlx2RMSCk6No

# Deploy
git add .
git commit -m "Initial bot deployment"
git push heroku main

# Start the worker
heroku ps:scale worker=1
```

## ☁️ Alternative: PythonAnywhere

### Step 1: Create Account
1. Go to [pythonanywhere.com](https://www.pythonanywhere.com)
2. Create free account

### Step 2: Upload Files
1. Upload your bot files
2. Set environment variable in bash:
   ```bash
   export BOT_TOKEN=8354109775:AAGzMLGe0032TWEQJdG4-tpNlx2RMSCk6No
   ```

### Step 3: Run Bot
```bash
python app.py
```

## 🔧 Files Needed for Deployment

Your project should have these files:
- `app.py` - Main bot code
- `requirements.txt` - Python dependencies
- `Procfile` - Tells platform how to run (for Heroku)
- `runtime.txt` - Python version (for Heroku)

## 🎉 After Deployment

Once deployed:
1. **Your bot will run 24/7** in the cloud
2. **No need for your computer** to be running
3. **Access from anywhere** - even where Telegram is blocked
4. **Go to Telegram** and search for `@Eearnn_bot`

## 💡 Pro Tips

- **Railway** gives you 500 hours free per month
- **Heroku** has a free tier (with sleep after 30 min inactivity)
- **PythonAnywhere** has a free tier with limitations

## 🆘 Need Help?

If you need help with deployment:
1. Choose a platform (Railway recommended)
2. Follow the steps above
3. Your bot will work from anywhere!

---

**Your bot is ready to deploy! 🚀**
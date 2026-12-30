# Cookie Jar - Render.com Deployment Guide

## 🚀 Deploy to Render in 5 Minutes!

Render.com offers free hosting for web apps with automatic deployments from Git.

---

## Prerequisites

- [ ] GitHub account (free)
- [ ] Render.com account (free) - sign up at https://render.com
- [ ] Git installed on your computer

---

## Step-by-Step Deployment

### Step 1: Create a Git Repository

1. **Initialize Git in your project folder:**

```bash
cd "c:\Users\ASUS\Desktop\cookie ctf\cookie jar"
git init
```

2. **Add all files:**

```bash
git add .
```

3. **Commit:**

```bash
git commit -m "Initial commit: Cookie Jar CTF Challenge"
```

---

### Step 2: Push to GitHub

**Option A: Create New Repository (Recommended)**

1. Go to https://github.com/new
2. Repository name: `cookie-jar-ctf`
3. Description: `Cookie Jar CTF Challenge - Web Exploitation`
4. Set to **Public** or **Private** (both work)
5. **Do NOT** initialize with README (we already have files)
6. Click **Create repository**

7. **Push your code:**

```bash
git remote add origin https://github.com/YOUR_USERNAME/cookie-jar-ctf.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

**Option B: Use GitHub Desktop**

1. Download GitHub Desktop: https://desktop.github.com
2. Open GitHub Desktop
3. File → Add Local Repository
4. Choose: `c:\Users\ASUS\Desktop\cookie ctf\cookie jar`
5. Click "Publish repository"

---

### Step 3: Deploy on Render

1. **Go to Render Dashboard:**
   - Visit: https://dashboard.render.com
   - Sign up/Login (can use GitHub account)

2. **Create New Web Service:**
   - Click **"New +"** button (top right)
   - Select **"Web Service"**

3. **Connect GitHub Repository:**
   - Click **"Connect account"** to link GitHub (first time only)
   - Find and select your `cookie-jar-ctf` repository
   - Click **"Connect"**

4. **Configure the Service:**

   Fill in these settings:

   ```
   Name:              cookie-jar-ctf
   Region:            Oregon (or closest to you)
   Branch:            main
   Root Directory:    (leave blank)
   Runtime:           Python 3
   Build Command:     pip install -r requirements.txt
   Start Command:     gunicorn --bind 0.0.0.0:$PORT --workers 2 --timeout 60 app:app
   ```

5. **Select Plan:**
   - Choose **"Free"** plan
   - Free tier includes:
     - ✅ 750 hours/month
     - ✅ Automatic HTTPS
     - ✅ Custom domain support
     - ⚠️ Sleeps after 15 min inactivity (wakes on request)

6. **Environment Variables (Optional):**
   - Scroll to **"Environment Variables"**
   - Click **"Add Environment Variable"**
   - Add:
     ```
     Key:   FLAG
     Value: COOKIES{wh0_b4k3d_th1s_c00k13}
     ```
   - Or use custom flag: `COOKIES{your_custom_flag_here}`

7. **Deploy:**
   - Click **"Create Web Service"**
   - Wait 2-5 minutes for deployment
   - Render will show build logs

---

### Step 4: Access Your Challenge

Once deployment completes:

1. **Your URL will be:**
   ```
   https://cookie-jar-ctf.onrender.com
   ```
   (or similar - Render shows it at top of dashboard)

2. **Test it:**
   - Open the URL in browser
   - You should see Grandma's Bakery!
   - Try accessing `/jar` - should get 403
   - Check `/robots.txt` - should work

3. **Share with players:**
   ```
   Challenge URL: https://your-app-name.onrender.com
   ```

---

## 🔧 Alternative: Deploy with render.yaml (Blueprint)

For faster redeployment, use the included `render.yaml`:

1. **In Render Dashboard:**
   - Click **"New +"** → **"Blueprint"**
   - Connect your GitHub repository
   - Render will auto-detect `render.yaml`
   - Click **"Apply"**

2. **Benefits:**
   - One-click deploy
   - Configuration stored in code
   - Easy to redeploy

---

## 🎯 Verify Deployment

Run these tests to verify everything works:

```bash
# Replace with your Render URL
export CHALLENGE_URL="https://cookie-jar-ctf.onrender.com"

# Test home page
curl $CHALLENGE_URL

# Test robots.txt
curl $CHALLENGE_URL/robots.txt

# Test baker's note
curl $CHALLENGE_URL/bakers_note.txt

# Test jar endpoint (should return 403)
curl -i $CHALLENGE_URL/jar

# Run automated solver
python solve.py $CHALLENGE_URL
```

---

## 📝 Update Your Documentation

After deployment, update player-facing docs:

**In CHALLENGE.md:**
```markdown
Challenge URL: https://cookie-jar-ctf.onrender.com
```

---

## 🔄 Redeploy / Update

**Automatic Deployment:**
Every time you push to GitHub, Render automatically redeploys!

```bash
# Make changes to your code
git add .
git commit -m "Updated challenge"
git push

# Render will automatically rebuild and deploy
```

**Manual Deployment:**
- Go to Render dashboard
- Click your service
- Click **"Manual Deploy"** → **"Deploy latest commit"**

---

## ⚙️ Advanced Configuration

### Custom Domain

1. In Render dashboard → Settings
2. Scroll to "Custom Domains"
3. Add your domain (e.g., `ctf.yourdomain.com`)
4. Update DNS with Render's CNAME
5. Free SSL included!

### Environment Variables

Update flag without redeploying:
1. Render dashboard → Environment
2. Edit `FLAG` variable
3. Click "Save Changes"
4. Service automatically restarts

### Scaling

Free tier limitations:
- ✅ Unlimited bandwidth
- ⚠️ Sleeps after 15min inactivity
- ⚠️ 512MB RAM
- ⚠️ 0.1 CPU

For CTF events with many players:
1. Upgrade to **Starter** plan ($7/month)
2. No sleep, more resources
3. Scale to multiple instances if needed

---

## 🐛 Troubleshooting

### Build Fails

**Check build logs:**
- Click on your service
- Go to "Logs" tab
- Look for Python/pip errors

**Common issues:**
```bash
# Wrong Python version
Solution: Check runtime.txt has python-3.11.0

# Missing dependencies
Solution: Verify requirements.txt is complete

# Wrong start command
Solution: Use: gunicorn --bind 0.0.0.0:$PORT --workers 2 app:app
```

### App Crashes

**Check runtime logs:**
- Render dashboard → Logs
- Look for Flask/Gunicorn errors

**Common fixes:**
```bash
# Port binding issue
Solution: App must use $PORT environment variable

# Import errors
Solution: Ensure all templates/static files are committed to Git
```

### Slow Response (Free Tier)

Free tier apps sleep after 15 minutes:
- First request wakes it up (20-30 seconds)
- Subsequent requests are fast
- For CTF: Upgrade to paid tier

---

## 💰 Cost Estimate

**Free Tier:**
- Cost: $0/month
- Perfect for: Testing, small CTFs, practice

**Starter Tier ($7/month):**
- No sleep
- Better performance
- Good for: Medium CTFs (50-200 players)

**Standard Tier ($25/month):**
- More resources
- Multiple instances
- Good for: Large CTFs (200+ players)

---

## 🎉 You're Live!

After deployment:

✅ Challenge is accessible worldwide  
✅ HTTPS enabled automatically  
✅ Auto-deploy on git push  
✅ Free monitoring and logs  
✅ 99.9% uptime guarantee  

**Share your challenge:**
```
🍪 Cookie Jar CTF Challenge
🌐 URL: https://cookie-jar-ctf.onrender.com
📚 Difficulty: Medium
🏆 Flag Format: COOKIES{...}
```

---

## 📞 Support

**Render Documentation:**
- https://render.com/docs

**Common Render Issues:**
- Build fails: Check Python version and requirements.txt
- App crashes: Check logs for errors
- Slow start: Normal on free tier (app sleeps)

**Challenge Issues:**
- Run test suite before deploy: `python test_challenge.py`
- Verify locally first: `python app.py`
- Check all files committed to Git

---

## 🔐 Security Notes

**For Production CTF:**
1. Keep source code private (private GitHub repo)
2. Don't commit `solve.py` to public repo
3. Use strong custom flag
4. Monitor logs for suspicious activity
5. Consider rate limiting for large events

---

## ✅ Deployment Checklist

Before going live:

- [ ] Code pushed to GitHub
- [ ] Render service created and deployed
- [ ] Challenge accessible at Render URL
- [ ] All routes working (/, /menu, /jar, /robots.txt, /bakers_note.txt)
- [ ] /jar returns 403 for customers
- [ ] Flag set correctly (environment variable)
- [ ] Tested solve script against Render URL
- [ ] Player documentation updated with Render URL
- [ ] Monitoring set up (Render dashboard)

---

**🚀 Ready to Deploy!**

Follow the steps above and your challenge will be live in minutes!

Good luck with your CTF! 🍪

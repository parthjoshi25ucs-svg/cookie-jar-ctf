# 🚀 Render Deployment Checklist

## ✅ Pre-Deployment

### Files Ready
- [x] `render.yaml` - Render configuration
- [x] `runtime.txt` - Python version
- [x] `requirements.txt` - Dependencies
- [x] `.dockerignore` - Build optimization
- [x] `app.py` - Updated for PORT environment variable
- [x] All templates in `/templates`
- [x] All static files in `/static`

### Local Testing
- [ ] Run `python app.py` and test at http://localhost:5000
- [ ] All pages load: /, /menu, /jar
- [ ] /jar returns 403 for customers
- [ ] /robots.txt accessible
- [ ] /bakers_note.txt accessible
- [ ] Run `python test_challenge.py http://localhost:5000`
- [ ] Run `python solve.py http://localhost:5000`
- [ ] All tests pass ✓

---

## 📤 Push to GitHub

### Step 1: Initialize Git
```bash
cd "c:\Users\ASUS\Desktop\cookie ctf\cookie jar"
git init
git add .
git commit -m "Cookie Jar CTF Challenge - Ready for Render"
```

### Step 2: Create GitHub Repository
1. [ ] Go to https://github.com/new
2. [ ] Name: `cookie-jar-ctf`
3. [ ] Description: "Cookie Jar CTF Challenge - Web Exploitation"
4. [ ] Set visibility (Public or Private)
5. [ ] **Don't** initialize with README
6. [ ] Click "Create repository"

### Step 3: Push Code
```bash
git remote add origin https://github.com/YOUR_USERNAME/cookie-jar-ctf.git
git branch -M main
git push -u origin main
```

Replace YOUR_USERNAME with your GitHub username!

- [ ] Code successfully pushed to GitHub
- [ ] Repository visible at github.com/YOUR_USERNAME/cookie-jar-ctf

---

## 🌐 Deploy to Render

### Step 1: Create Account
- [ ] Go to https://render.com
- [ ] Sign up (use GitHub account for easier setup)
- [ ] Verify email if required

### Step 2: Connect Repository
1. [ ] Click "New +" → "Web Service"
2. [ ] Connect GitHub account (first time only)
3. [ ] Find and select `cookie-jar-ctf` repository
4. [ ] Click "Connect"

### Step 3: Configure Service

Render should auto-detect settings from `render.yaml`:

- [ ] Name: `cookie-jar-ctf`
- [ ] Region: `oregon` (or closest to you)
- [ ] Branch: `main`
- [ ] Build Command: `pip install -r requirements.txt`
- [ ] Start Command: `gunicorn --bind 0.0.0.0:$PORT --workers 2 --timeout 60 app:app`

### Step 4: Environment Variables
- [ ] Check environment variables tab
- [ ] Verify `FLAG` is set (from render.yaml)
- [ ] Optional: Change flag to custom value

### Step 5: Select Plan
- [ ] Choose "Free" tier
- [ ] Review: 750 hours/month, sleeps after 15min inactive

### Step 6: Deploy
- [ ] Click "Create Web Service"
- [ ] Wait 2-5 minutes for build
- [ ] Watch build logs for any errors

---

## ✅ Post-Deployment Testing

### Basic Tests

Your Render URL will be: `https://cookie-jar-ctf.onrender.com`

- [ ] Home page loads: https://your-url.onrender.com
- [ ] Menu page works: https://your-url.onrender.com/menu
- [ ] Jar returns 403: https://your-url.onrender.com/jar
- [ ] robots.txt accessible: https://your-url.onrender.com/robots.txt
- [ ] Baker's note accessible: https://your-url.onrender.com/bakers_note.txt
- [ ] 404 page works for invalid URLs

### Automated Testing

```bash
# Set your Render URL
$RENDER_URL = "https://cookie-jar-ctf.onrender.com"

# Run solver
python solve.py $RENDER_URL

# Expected: Flag captured successfully
```

- [ ] Solve script runs successfully
- [ ] Flag captured: `COOKIES{wh0_b4k3d_th1s_c00k13}`

### Visual Testing
- [ ] Fonts load correctly (Pacifico, Quicksand)
- [ ] CSS styling applied
- [ ] JavaScript animations work (GSAP)
- [ ] SVG graphics display
- [ ] Responsive on mobile
- [ ] No console errors

---

## 📝 Update Documentation

### For Players

Update `CHALLENGE.md` with your Render URL:

```markdown
Challenge URL: https://cookie-jar-ctf.onrender.com
```

### For Sharing

**CTF Platform Entry:**
```
Title: Cookie Jar
Category: Web Exploitation
Difficulty: Medium
Points: 300-400
Description: See CHALLENGE.md
URL: https://cookie-jar-ctf.onrender.com
Flag: COOKIES{wh0_b4k3d_th1s_c00k13}
```

**Social Media:**
```
🍪 New CTF Challenge: Cookie Jar
🌐 https://cookie-jar-ctf.onrender.com
📊 Difficulty: Medium
🏆 Can you crack Grandma's secret recipe?
#CTF #WebSecurity #Hacking
```

---

## 🔄 Maintenance

### Monitor Status
- [ ] Bookmark Render dashboard
- [ ] Check deployment status regularly
- [ ] Monitor logs for errors
- [ ] Watch for unusual traffic

### Auto-Deploy Setup
Any git push will trigger automatic redeploy:

```bash
# Make changes
git add .
git commit -m "Update challenge"
git push

# Render automatically rebuilds and deploys
```

- [ ] Test auto-deploy by making a small change

### Manual Deploy
If needed:
1. [ ] Go to Render dashboard
2. [ ] Click your service
3. [ ] Click "Manual Deploy" → "Deploy latest commit"

---

## 🎯 Launch Preparation

### Before Announcing to Players

- [ ] Challenge fully deployed and tested
- [ ] All routes working correctly
- [ ] Solve script verified against live URL
- [ ] Flag is correct
- [ ] Player documentation updated with URL
- [ ] Support contact ready (you or your team)
- [ ] Monitoring set up (Render logs)

### Launch Announcement

**Ready to Share:**
```
🍪 Cookie Jar CTF Challenge - NOW LIVE!

🌐 URL: https://cookie-jar-ctf.onrender.com
📊 Difficulty: Medium
⏱️ Estimated Time: 20-30 minutes
🏆 Flag Format: COOKIES{...}

Your mission: Find the secret recipe hidden 
in Grandma's cookie jar!

Good luck! 🍀
```

---

## 🆘 Troubleshooting

### Build Failed
- [ ] Check Render build logs
- [ ] Verify all files pushed to GitHub: `git status`
- [ ] Check requirements.txt format
- [ ] Verify runtime.txt: `python-3.11.0`

### App Crashes
- [ ] Check Render runtime logs
- [ ] Look for Python errors
- [ ] Verify environment variables set
- [ ] Test locally first

### Slow Response
- [ ] Normal on free tier (first request wakes app)
- [ ] Consider upgrading if for large CTF
- [ ] Use uptime monitor to keep awake

### Can't Access
- [ ] Verify URL is correct
- [ ] Check Render service status
- [ ] Try incognito/private browsing
- [ ] Check if firewall blocking

---

## 💰 Upgrade Options (Optional)

### If Free Tier Limitations are an Issue:

**Starter Tier - $7/month:**
- [ ] No sleep (always awake)
- [ ] Better performance
- [ ] Good for 50-200 players

**To Upgrade:**
1. [ ] Render dashboard → Your service
2. [ ] Settings → Change plan
3. [ ] Select "Starter"
4. [ ] Add payment method

---

## ✅ Final Checklist

Before going live with players:

**Technical:**
- [ ] ✅ Challenge deployed to Render
- [ ] ✅ All pages accessible
- [ ] ✅ Exploit chain works end-to-end
- [ ] ✅ Flag captures successfully
- [ ] ✅ No errors in logs
- [ ] ✅ Performance acceptable

**Documentation:**
- [ ] ✅ Player-facing docs updated with URL
- [ ] ✅ Hints prepared (if needed)
- [ ] ✅ Solution verified

**Operations:**
- [ ] ✅ Monitoring set up
- [ ] ✅ Support contact ready
- [ ] ✅ Backup plan if site goes down
- [ ] ✅ Way to contact players if issues

**Launch:**
- [ ] ✅ Announcement prepared
- [ ] ✅ Ready to share URL
- [ ] ✅ Ready to monitor and support

---

## 🎉 You're Ready to Launch!

**Your Render URL:**
```
https://cookie-jar-ctf.onrender.com
```

**Flag:**
```
COOKIES{wh0_b4k3d_th1s_c00k13}
```

**Difficulty:** Medium  
**Expected Solve Time:** 20-30 minutes

---

**🚀 All systems go! Good luck with your CTF! 🍪**

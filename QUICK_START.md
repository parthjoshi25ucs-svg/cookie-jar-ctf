# Cookie Jar - Quick Start Guide

## 🚀 Launch in 60 Seconds

### Prerequisites
- Docker installed
- Docker Compose installed
- Port 5000 available

### Start the Challenge

**Windows:**
```cmd
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

**Manual:**
```bash
docker-compose up --build
```

### Access
Open browser to: **http://localhost:5000**

---

## 🧪 Verify It Works

### Quick Test
```bash
python test_challenge.py http://localhost:5000
```

### Expected Output
```
✓ Connected to http://localhost:5000
✓ All pages accessible
✓ Session cookie created correctly
✓ Hints discoverable
✓ Exploit works
✓ No flag leakage

🎉 All tests passed!
```

---

## 🔓 Solve the Challenge

### Automated
```bash
python solve.py http://localhost:5000
```

### Manual Steps
1. Visit http://localhost:5000
2. Check `/robots.txt`
3. Read `/bakers_note.txt`
4. Find secret: `snickerdoodle1987`
5. Forge cookie with role=head_baker
6. Access `/jar` to get flag

---

## 📋 What You Get

### For Players
- **CHALLENGE.md** - Challenge description and hints
- **Challenge URL** - http://localhost:5000 (or your deployed URL)

### For Organizers
- **README.md** - Full documentation
- **SOLUTION.md** - Complete walkthrough
- **DEPLOYMENT.md** - Deployment options
- **solve.py** - Automated solver
- **test_challenge.py** - Test suite

---

## 🎯 Challenge Info

**Name:** Cookie Jar  
**Theme:** Grandma's Bakery  
**Type:** Web Exploitation  
**Difficulty:** Medium  
**Flag:** `COOKIES{wh0_b4k3d_th1s_c00k13}`  
**Vuln:** Weak Flask secret key  

---

## 🛠️ Common Commands

```bash
# Start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down

# Test
python test_challenge.py

# Solve
python solve.py

# Rebuild
docker-compose up --build
```

---

## 🔧 Customize

### Change Flag
Edit `docker-compose.yml`:
```yaml
environment:
  - FLAG=COOKIES{your_custom_flag}
```

### Change Port
Edit `docker-compose.yml`:
```yaml
ports:
  - "8080:5000"  # Use port 8080 instead
```

---

## ❓ Troubleshooting

### Port Already in Use
```bash
# Change port in docker-compose.yml or:
docker-compose down
# Kill process on port 5000
```

### Docker Issues
```bash
docker system prune -a
docker-compose build --no-cache
docker-compose up
```

### Challenge Not Loading
```bash
# Check container status
docker-compose ps

# Check logs
docker-compose logs web

# Restart
docker-compose restart
```

---

## ✅ Pre-Deployment Checklist

- [ ] Challenge starts successfully
- [ ] All pages load (home, menu, jar)
- [ ] /jar returns 403 for customers
- [ ] Hints accessible (robots.txt, bakers_note.txt)
- [ ] Test suite passes
- [ ] Solve script works
- [ ] Flag configured correctly
- [ ] No sensitive data in source

---

## 📞 Need Help?

1. **Read README.md** - Comprehensive documentation
2. **Check SOLUTION.md** - Verify expected behavior
3. **Run test suite** - `python test_challenge.py`
4. **Check logs** - `docker-compose logs`

---

## 🎓 Learning Path

### For Players
1. Read CHALLENGE.md
2. Explore the website
3. Use enumeration techniques
4. Understand Flask sessions
5. Forge authentication cookie
6. Capture the flag

### For Organizers
1. Read README.md (this file)
2. Deploy with docker-compose
3. Test with test_challenge.py
4. Verify with solve.py
5. Review SOLUTION.md
6. Share CHALLENGE.md with players

---

## 📊 Expected Player Stats

- **Average Solve Time:** 20-30 minutes
- **Fast Players:** 10-15 minutes
- **With All Hints:** 30-45 minutes

---

## 🎉 You're Ready!

```
 ____             _    _        _             
/ ___|___   ___ | | _(_) ___  | | __ _ _ __ 
| |   / _ \ / _ \| |/ / |/ _ \ | |/ _` | '__|
| |__| (_) | (_) |   <| |  __/ | | (_| | |   
 \____\___/ \___/|_|\_\_|\___| |_|\__,_|_|   

🍪 Grandma's Bakery CTF Challenge
✅ Ready for deployment
🎯 Medium difficulty
🏆 Flag: COOKIES{wh0_b4k3d_th1s_c00k13}
```

**Happy hacking! 🍪**

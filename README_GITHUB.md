# 🍪 Cookie Jar - Web CTF Challenge

<div align="center">

![CTF Challenge](https://img.shields.io/badge/CTF-Web%20Exploitation-orange)
![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![License](https://img.shields.io/badge/License-Educational-purple)

**A beautifully crafted web exploitation challenge featuring Flask session forgery**

[Live Demo](#) • [Documentation](#documentation) • [Deploy](#deployment)

</div>

---

## 📖 Overview

**Cookie Jar** is a medium-difficulty web CTF challenge themed around "Grandma's Bakery." Players must discover a weak Flask secret key through enumeration and forge a session cookie to access a protected resource and capture the flag.

### 🎯 Challenge Details

- **Category:** Web Exploitation
- **Difficulty:** Medium
- **Solve Time:** 20-30 minutes
- **Flag Format:** `COOKIES{...}`
- **Vulnerability:** Weak Flask secret key (intentional)

### ✨ Features

- 🎨 **Professional Design:** Warm bakery aesthetic with polished UI
- 🎬 **GSAP Animations:** Smooth, non-intrusive animations throughout
- ♿ **Accessible:** WCAG AA compliant, keyboard navigation, screen reader friendly
- 📱 **Responsive:** Mobile-first design that works on all devices
- 🎨 **SVG Graphics:** All illustrations drawn with inline SVG (no external images)
- 🐳 **Docker Ready:** Containerized for easy deployment
- 📚 **Complete Documentation:** Player guides, solution writeup, and organizer docs

---

## 🚀 Quick Start

### Local Development

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/cookie-jar-ctf.git
cd cookie-jar-ctf

# Install dependencies
pip install -r requirements.txt

# Run the challenge
python app.py

# Access at http://localhost:5000
```

### Docker

```bash
# Build and run
docker-compose up --build

# Access at http://localhost:5000
```

---

## 🎮 For Players

### Challenge Description

Welcome to **Grandma's Bakery**, a family business that's been baking delicious cookies since 1987!

Your mission: Find the secret recipe hidden in Grandma's famous cookie jar. The jar is locked, and only the **head_baker** has permission to open it.

Can you find a way to become the head baker and claim the flag?

### Getting Started

1. Visit the challenge URL
2. Explore all available pages
3. Use web enumeration techniques
4. Find the hidden clues
5. Forge your way to the top!

**Hint:** Every good bakery has a robots.txt file...

---

## 📚 Documentation

- **[CHALLENGE.md](CHALLENGE.md)** - Player-facing challenge description
- **[SOLUTION.md](SOLUTION.md)** - Complete walkthrough (organizers only)
- **[RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md)** - Deploy to Render.com guide
- **[README.md](README.md)** - Full technical documentation

---

## 🛠️ Tech Stack

- **Backend:** Python 3.11, Flask 3.0.0
- **WSGI:** Gunicorn
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Animations:** GSAP 3.12.4 + ScrollTrigger
- **Fonts:** Google Fonts (Pacifico, Quicksand)
- **Deployment:** Docker, Docker Compose, Render.com

---

## 🌐 Deployment

### Render.com (Recommended)

One-click deploy to Render:

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

Or follow the [detailed deployment guide](RENDER_DEPLOYMENT.md).

### Other Platforms

- **Docker:** `docker-compose up`
- **Heroku:** Compatible with Heroku Python buildpack
- **AWS:** ECS, Elastic Beanstalk, or Lambda
- **GCP:** Cloud Run, App Engine
- **Azure:** Container Instances, App Service

---

## 🧪 Testing

### Run Test Suite

```bash
python test_challenge.py http://localhost:5000
```

### Automated Solver

```bash
python solve.py http://localhost:5000
```

### Expected Output

```
✓ All pages accessible
✓ Session cookies working
✓ Hints discoverable
✓ Exploit successful
✓ Flag captured: COOKIES{wh0_b4k3d_th1s_c00k13}
```

---

## 🎓 Learning Objectives

Players will learn:

1. **Web Enumeration:** Finding hidden files via robots.txt
2. **Flask Sessions:** Understanding session cookie structure
3. **OSINT Techniques:** Connecting clues from multiple sources
4. **Cookie Manipulation:** Forging signed session cookies
5. **Tool Usage:** Using flask-unsign or writing custom exploits
6. **Security Principles:** Importance of strong secret keys

---

## 🏆 Solution Overview

<details>
<summary>Click to reveal solution steps (SPOILERS!)</summary>

1. Explore the website (home, menu, jar pages)
2. Check `/robots.txt` → find `/bakers_note.txt`
3. Read baker's note → discover secret: `snickerdoodle1987`
4. Analyze Flask session cookie structure
5. Forge new cookie with `role=head_baker`
6. Access `/jar` with forged cookie
7. Capture flag: `COOKIES{wh0_b4k3d_th1s_c00k13}`

**Tools:** flask-unsign, Python itsdangerous library, or custom exploit

</details>

---

## 🔐 Security

### Intentional Vulnerability

This challenge contains an **intentionally weak secret key** for educational purposes:
- Secret: `snickerdoodle1987`
- Discoverable through enumeration
- Used to teach session forgery concepts

### Production Security

The challenge includes proper security measures:
- ✅ Debug mode disabled
- ✅ No XSS (Jinja2 auto-escaping)
- ✅ No SQL injection (no database)
- ✅ No path traversal
- ✅ No flag leakage in client code
- ✅ Docker security (non-root user, read-only filesystem)

---

## 🎨 Screenshots

### Home Page
Beautiful bakery-themed landing page with animated floating cookies.

### Menu
Six delicious cookie varieties with the signature Snickerdoodle.

### Locked Jar (403)
Animated jar with shaking, rattling lid, and bouncing padlock.

### Unlocked Jar (200)
Flag reveal with lid flying off and particle burst effects.

---

## 📊 Project Stats

- **Total Files:** 23
- **Total Lines:** ~3,750
- **Python Code:** 778 lines
- **HTML Templates:** 531 lines
- **CSS:** 620 lines
- **JavaScript:** 77 lines
- **Documentation:** 1,600+ lines

---

## 🤝 Contributing

This is an educational CTF challenge. Contributions are welcome!

**Please do not:**
- Remove the intentional vulnerability
- Add unintended vulnerabilities
- Publish solutions publicly without spoiler warnings

---

## 📄 License

Educational use only. This challenge is designed for authorized CTF competitions and learning environments.

**⚠️ The intentional vulnerability is for educational purposes only and must never be used in production systems.**

---

## 🙏 Acknowledgments

- Flask framework for elegant Python web development
- GSAP for smooth animations
- Render.com for free hosting
- The CTF community for inspiration

---

## 📞 Support

**For Organizers:**
- Full documentation in `/docs`
- Test suite: `test_challenge.py`
- Automated solver: `solve.py`

**For Players:**
- Read CHALLENGE.md for instructions
- Use progressive hints if stuck
- Ask organizers for support

---

<div align="center">

**Made with 🍪 for the CTF community**

[Report Bug](https://github.com/YOUR_USERNAME/cookie-jar-ctf/issues) • [Request Feature](https://github.com/YOUR_USERNAME/cookie-jar-ctf/issues)

⭐ Star this repo if you found it useful!

</div>

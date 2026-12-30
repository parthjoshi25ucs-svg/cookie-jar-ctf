# Cookie Jar - Complete CTF Challenge

## 📋 Project Overview

**Challenge Name:** Cookie Jar  
**Theme:** Grandma's Bakery (since 1987)  
**Type:** Web Exploitation  
**Difficulty:** Medium  
**Flag:** `COOKIES{wh0_b4k3d_th1s_c00k13}`

A fully-featured, production-ready web CTF challenge with professional UI/UX, smooth animations, and an intentional Flask session forgery vulnerability.

---

## ✨ Key Features

### Technical Stack
- **Backend:** Python 3.11, Flask 3.0.0, Gunicorn
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Animations:** GSAP 3.12.4 with ScrollTrigger
- **Deployment:** Docker, Docker Compose
- **Templates:** Jinja2

### Challenge Mechanics
- Session-based authentication using Flask cookies
- Weak secret key: `snickerdoodle1987`
- Role-based access control (customer vs head_baker)
- Progressive hints through enumeration
- Clean vulnerability with no unintended exploits

### User Experience
- **Polished Design:** Warm bakery theme with professional aesthetics
- **Responsive:** Mobile-first design, works on all screen sizes
- **Accessible:** Keyboard navigation, focus indicators, motion preferences
- **Animated:** GSAP-powered animations that degrade gracefully
- **SVG Graphics:** All illustrations drawn with inline SVG

---

## 📁 Complete File Structure

```
cookie-jar/
├── 📄 app.py                    # Flask application (243 lines)
├── 📄 requirements.txt          # Pinned Python dependencies
├── 🐳 Dockerfile               # Production container setup
├── 🐳 docker-compose.yml       # Orchestration config
├── 📄 .gitignore               # Git ignore patterns
│
├── 📂 templates/               # Jinja2 templates
│   ├── base.html              # Base layout with navigation
│   ├── home.html              # Landing page with animations
│   ├── menu.html              # Cookie menu with reveal animations
│   ├── jar.html               # Protected resource (locked/unlocked)
│   └── 404.html               # Custom error page
│
├── 📂 static/                  # Static assets
│   ├── style.css              # Complete styling (600+ lines)
│   └── main.js                # Page transitions and utilities
│
├── 📚 CHALLENGE.md             # Player-facing description
├── 📚 SOLUTION.md              # Detailed walkthrough
├── 📚 README.md                # Organizer documentation
├── 📚 DEPLOYMENT.md            # Deployment guide
├── 📚 PROJECT_SUMMARY.md       # This file
│
├── 🐍 solve.py                 # Automated solver script
├── 🐍 test_challenge.py        # Comprehensive test suite
│
├── 🚀 start.sh                 # Quick start (Linux/Mac)
└── 🚀 start.bat                # Quick start (Windows)
```

---

## 🎯 Challenge Flow

### Player Journey

1. **Discovery** → Visit site, explore pages (Home, Menu, Jar)
2. **Enumeration** → Check `/robots.txt`, discover `/bakers_note.txt`
3. **Information Gathering** → Read note, connect clues (Snickerdoodle + 1987)
4. **Analysis** → Examine session cookie structure
5. **Exploitation** → Forge `head_baker` session using discovered secret
6. **Victory** → Access `/jar` and retrieve flag

### Time to Solve
- **Fast Players:** 10-15 minutes
- **Average Players:** 20-30 minutes
- **With Hints:** 30-45 minutes

---

## 🎨 Pages & Features

### 1. Home Page (`/`)
- Hero section with staggered text animation
- Three floating cookies with parallax effect
- Rising steam animation
- Call-to-action buttons
- About section with scroll reveal

### 2. Menu Page (`/menu`)
- Six cookie varieties displayed as cards
- Snickerdoodle marked as "★ Signature"
- Cards reveal on scroll with stagger
- Cookies rotate on hover
- Responsive grid layout

### 3. Cookie Jar (`/jar`)

**Locked State (role=customer):**
- 403 Forbidden response
- Jar shakes periodically
- Lid rattles
- Padlock bounces
- Hint message displayed

**Unlocked State (role=head_baker):**
- 200 OK response
- Lid flies off with rotation
- Particle burst (crumbs and sprinkles)
- Recipe card scales in
- Flag types itself character by character

### 4. Hidden Pages
- `/robots.txt` - Points to baker's note
- `/bakers_note.txt` - Contains secret key hint
- `/404` - Custom error page with broken cookie animation

---

## 🔐 Vulnerability Details

### Type
Insecure Session Management / Weak Secret Key

### Root Cause
Flask application uses predictable secret key for session signing:
```python
app.secret_key = "snickerdoodle1987"
```

### Exploitation
1. Discover secret key through OSINT
2. Decode existing session cookie
3. Modify `role` from `customer` to `head_baker`
4. Re-sign cookie with discovered secret
5. Submit forged cookie to `/jar` endpoint

### Tools
- `flask-unsign` (CLI tool)
- `itsdangerous` (Python library)
- Custom solve script (provided)

---

## 🛠️ Setup & Testing

### Quick Start

```bash
# Start challenge
docker-compose up --build

# Access at http://localhost:5000
```

### Run Tests

```bash
# Comprehensive test suite
python test_challenge.py http://localhost:5000

# Automated solver
python solve.py http://localhost:5000
```

### Manual Testing

```bash
# Check all endpoints
curl http://localhost:5000/
curl http://localhost:5000/menu
curl http://localhost:5000/jar          # Should return 403
curl http://localhost:5000/robots.txt
curl http://localhost:5000/bakers_note.txt

# Forge and test cookie
python solve.py http://localhost:5000
```

---

## 📊 Testing Checklist

The included `test_challenge.py` validates:

- ✅ Basic connectivity
- ✅ All pages return correct status codes
- ✅ Session cookie creation and structure
- ✅ Hints present in robots.txt and baker's note
- ✅ Exploit chain (forge cookie → access jar)
- ✅ No flag leakage in public pages
- ✅ No secret key in client-side code
- ✅ Static files load correctly

---

## 🎓 Learning Objectives

Players will learn:

1. **Web Enumeration**
   - Checking common files (robots.txt)
   - Following discovery trails

2. **Flask Internals**
   - How Flask sessions work
   - Session cookie structure
   - Signing mechanism

3. **Cryptographic Concepts**
   - HMAC signing
   - Base64 encoding
   - Importance of secret keys

4. **Tool Usage**
   - flask-unsign
   - itsdangerous library
   - Browser DevTools

5. **Security Principles**
   - Never use predictable secrets
   - Session management best practices
   - Defense in depth

---

## 🔒 Security Measures

### Intentional Vulnerability
- Weak secret key (for educational purposes)

### Protected Against
- ✅ XSS (Jinja2 auto-escaping)
- ✅ SQL Injection (no database)
- ✅ Path Traversal (explicit routing)
- ✅ CSRF (no state-changing forms)
- ✅ SSRF (no outbound requests)
- ✅ Information Leakage (flag only on authenticated page)

### Docker Security
- Non-root user (uid 1000)
- Read-only filesystem
- No new privileges
- Minimal base image

---

## 📱 Accessibility & UX

### Responsive Design
- Mobile-first approach
- Breakpoints at 768px
- Touch-friendly buttons
- Readable font sizes

### Accessibility
- Semantic HTML5
- ARIA labels where needed
- Keyboard navigation support
- Focus visible indicators
- High contrast ratios (WCAG AA)
- Respects `prefers-reduced-motion`

### Progressive Enhancement
- Works without JavaScript
- Works without GSAP
- Graceful degradation
- Content-first approach

---

## 🎯 Deployment Options

### Local Development
```bash
python app.py
# Access at http://localhost:5000
```

### Docker Compose (Recommended)
```bash
docker-compose up -d
```

### Kubernetes
```bash
kubectl apply -f k8s-deployment.yaml
```

### Cloud Platforms
- AWS ECS/Fargate
- Google Cloud Run
- Azure Container Instances
- DigitalOcean App Platform

See `DEPLOYMENT.md` for detailed instructions.

---

## 📈 Scaling Recommendations

| Event Size | Setup | Resources |
|------------|-------|-----------|
| < 50 players | Single container | 2 CPU, 2GB RAM |
| 50-200 players | 2-3 replicas + nginx | 4 CPU, 4GB RAM |
| 200+ players | Kubernetes + HPA | 8+ CPU, 8GB+ RAM |

---

## 🎨 Design System

### Colors
```css
--cream: #FFF8DC          /* Background */
--caramel: #D2691E        /* Primary */
--chocolate: #8B4513      /* Text */
--dark-chocolate: #654321 /* Dark text */
--berry-pink: #DB7093     /* Accent */
--soft-cream: #FAEBD7     /* Backgrounds */
--light-brown: #DEB887    /* Muted */
```

### Typography
- **Display Font:** Pacifico (cursive)
- **Body Font:** Quicksand (sans-serif)
- **Code Font:** Courier New (monospace)

### Animation Timing
- **Fast:** 0.3s (transitions)
- **Medium:** 0.6-0.8s (reveals)
- **Slow:** 1-2s (ambient animations)

---

## 📦 Dependencies

### Python (Pinned)
```
Flask==3.0.0
Werkzeug==3.0.1
Jinja2==3.1.2
itsdangerous==2.1.2
gunicorn==21.2.0
```

### JavaScript (CDN)
```
GSAP 3.12.4
ScrollTrigger 3.12.4
```

### Fonts (Google Fonts)
```
Pacifico
Quicksand (400, 500, 600, 700)
```

---

## 🤝 Usage Rights

This challenge is provided for authorized CTF competitions and educational purposes. The intentional vulnerability is for learning and must never be deployed in production systems.

---

## 📞 Support

### For Organizers

**Documentation:**
- `README.md` - Setup and overview
- `SOLUTION.md` - Complete walkthrough
- `DEPLOYMENT.md` - Deployment guide

**Scripts:**
- `test_challenge.py` - Validation
- `solve.py` - Verification

### For Players

**Provide:**
- `CHALLENGE.md` only
- Challenge URL
- Progressive hints (if needed)

**Do NOT provide:**
- Source code
- Solution writeup
- Solve script

---

## ✅ Final Checklist

Before deployment:

- [ ] All files present
- [ ] Flag configured (if custom)
- [ ] Test suite passes
- [ ] Solve script works
- [ ] Manual testing complete
- [ ] Documentation reviewed
- [ ] No sensitive data exposed
- [ ] Backups created
- [ ] Monitoring configured
- [ ] Support contact available

---

## 🎉 Summary

**Cookie Jar** is a complete, production-ready web CTF challenge featuring:

✨ Professional design with smooth animations  
🔐 Clean, well-defined vulnerability  
📚 Comprehensive documentation  
🧪 Full test coverage  
🐳 Docker-ready deployment  
♿ Accessible and responsive  
🎯 Appropriate medium difficulty  
🏆 Engaging player experience  

**Status:** ✅ READY FOR DEPLOYMENT

---

**Happy hacking! 🍪**

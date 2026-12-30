# Cookie Jar - Feature Showcase

## 🎨 Visual Design Features

### Color Palette
```
🟡 Cream       #FFF8DC  - Warm background
🟤 Caramel     #D2691E  - Primary brand color
🟫 Chocolate   #8B4513  - Text and accents
🌑 Dark Choc   #654321  - Deep contrast
🌸 Berry Pink  #DB7093  - Call-to-action
🟡 Soft Cream  #FAEBD7  - Secondary background
🟤 Light Brown #DEB887  - Muted elements
```

### Typography
- **Display Font:** Pacifico (Google Fonts)
  - Used for: Headings, brand name, decorative text
  - Style: Cursive, playful, friendly
  
- **Body Font:** Quicksand (Google Fonts)
  - Weights: 400, 500, 600, 700
  - Used for: Paragraphs, navigation, buttons
  - Style: Rounded, modern, readable

- **Code Font:** Courier New
  - Used for: Flag display
  - Style: Monospace, technical

---

## 🎬 Animation Features

### Home Page Animations

**Hero Section:**
- ✨ Title lines fade in with stagger (0.2s delay)
- ✨ Subtitle slides up with fade
- ✨ Buttons appear with delay
- ⏱️ Total sequence: 1.5 seconds

**Floating Cookies:**
- 🍪 Three cookies float at different speeds
- 🔄 Infinite yoyo animation
- 🌊 Gentle parallax effect (Y: -30 to -40px)
- 🔁 Rotation: ±15-25 degrees
- ⏱️ Duration: 3-4 seconds each

**Steam Animation:**
- 💨 Three steam paths rise and fade
- 🔄 Infinite loop
- 📉 Opacity: 0.6 → 0
- ⬆️ Y: -20 to -25px
- ⏱️ Duration: 2-2.3 seconds

**About Section:**
- 📜 Scroll-triggered reveal
- ⬆️ Slides up with fade
- 🎯 Trigger: When 80% in viewport

### Menu Page Animations

**Page Header:**
- 📝 Title fades in from below
- 📝 Subtitle follows with delay
- ⏱️ Total: 1.1 seconds

**Cookie Cards:**
- 🃏 Reveal on scroll with stagger (0.15s)
- ⬆️ Slide up 60px with fade
- 🎯 Trigger: Grid enters viewport
- 🔄 Rotate 360° on hover (0.6s, back ease)

### Jar Page - Locked State

**Jar Animation:**
- 🏺 Shakes left-right (±5px)
- ⏱️ 0.1s shake, 2s pause, repeat
- 🔄 Infinite loop

**Lid Rattle:**
- 🎩 Rotates ±3 degrees
- ⏱️ 0.08s rotation, 2.2s pause
- 🔄 Infinite loop

**Padlock Bounce:**
- 🔒 Bounces up 10px
- ⏱️ 0.3s bounce, 2.5s pause
- 🔄 Infinite loop

**Hint Text:**
- 💡 Fades in slowly (1s delay)

### Jar Page - Unlocked State

**Lid Flies Off:**
- 🚀 Y: -200px, X: +50px
- 🔄 Rotates 180°
- ⏱️ 1.2s with 0.5s delay
- 📈 Power2.out ease

**Particle Burst:**
- 💥 7 particles explode radially
- 🌟 Crumbs and sprinkles
- 📐 Distance: 150-200px
- 📉 Opacity → 0, Scale → 0
- ⏱️ 1.5s with 0.8s delay

**Recipe Card:**
- 📋 Scales from 0 with back ease
- ⏱️ 0.8s with 1.5s delay
- 🎉 Dramatic entrance

**Flag Typing:**
- ⌨️ Types character by character
- ⏱️ 80ms per character
- ⏰ Starts at 2.3s
- 🎯 `COOKIES{wh0_b4k3d_th1s_c00k13}`

### 404 Page Animations

**Broken Cookie:**
- 🍪 Two halves separate
- ↔️ X: ±30px
- 🔄 Rotation: ±20°
- ⏱️ 1s elastic bounce

**Falling Crumbs:**
- 🌧️ 3 crumbs drop sequentially
- ⬆️ Y: -50px with fade in
- ⏱️ 0.8s with 0.1s stagger
- 📈 Bounce ease

**Text Elements:**
- 📝 Code scales from 0 (back ease)
- 📝 Title slides up with fade
- 📝 Messages stagger in
- 📝 Buttons appear last

---

## 🎨 SVG Graphics

### Cookie Illustrations
```
Structure:
- Main circle (cookie body)
- 4-6 small circles (chocolate chips)
- Stroke outline for definition
```

**Variations:**
1. **Standard Cookie** - Caramel with dark chips
2. **Light Cookie** - Tan with medium chips
3. **Rich Cookie** - Sandy brown with chips

### Cookie Jar SVG
```
Components:
- Lid (ellipse + handle rectangle)
- Jar opening (top ellipse)
- Jar body (rounded rectangle)
- Jar base (bottom ellipse)
- Label (rounded rectangle with text)
- Glass effect (opacity layers)
```

### Padlock Icon
```
Structure:
- Body (rounded rectangle, gold)
- Shackle (curved path)
- Keyhole (circle + line)
```

### Broken Cookie (404)
```
Structure:
- Two semicircular paths
- Chocolate chips on each half
- Crumb circles below
```

---

## 📱 Responsive Design

### Breakpoints

**Desktop (> 768px):**
- Full navigation menu
- Hero title: 4rem
- Cookie grid: auto-fit columns
- 3 floating cookies visible

**Tablet/Mobile (≤ 768px):**
- Stacked navigation
- Hero title: 2.5rem
- Cookie grid: single column
- Floating cookies repositioned

### Mobile Optimizations
- Touch-friendly buttons (min 48x48px)
- Larger tap targets
- Reduced animation complexity
- Optimized font sizes
- Simplified layouts

---

## ♿ Accessibility Features

### Keyboard Navigation
- ✅ All interactive elements focusable
- ✅ Tab order logical
- ✅ Enter key activates buttons
- ✅ Focus visible indicators (3px outline)
- ✅ Skip-to-content support

### Screen Reader Support
- ✅ Semantic HTML5 elements
- ✅ Alt text for images
- ✅ ARIA labels where needed
- ✅ Proper heading hierarchy
- ✅ Meaningful link text

### Visual Accessibility
- ✅ High contrast ratios (WCAG AA)
- ✅ Readable font sizes (min 16px)
- ✅ No color-only information
- ✅ Clear focus indicators
- ✅ Sufficient spacing

### Motion Preferences
- ✅ Respects prefers-reduced-motion
- ✅ All animations skippable
- ✅ Content visible without animations
- ✅ Fallback styles provided

---

## 🔐 Security Features

### Application Security
- ✅ Debug mode disabled
- ✅ No sensitive data in responses
- ✅ Proper error handling
- ✅ XSS protection (Jinja2 escaping)
- ✅ No SQL injection (no database)
- ✅ No path traversal
- ✅ CSRF protection (no state changes)

### Cookie Security
- ✅ HttpOnly flag
- ✅ SameSite=Lax
- ✅ Secure flag (when HTTPS)
- ⚠️ Intentionally weak secret (for CTF)

### Docker Security
- ✅ Non-root user (uid 1000)
- ✅ Read-only filesystem
- ✅ No new privileges
- ✅ Minimal base image
- ✅ Explicit exposed ports
- ✅ Tmpfs for /tmp

### Content Security
- ✅ Flag never in client-side code
- ✅ Secret never in client-side code
- ✅ No debug information leaked
- ✅ Error messages sanitized

---

## 🚀 Performance Features

### Optimization
- ✅ Minimal dependencies
- ✅ No build step required
- ✅ CDN for GSAP (cached globally)
- ✅ Inline SVGs (no image requests)
- ✅ Single CSS file (640 lines)
- ✅ Single JS file (77 lines)
- ✅ Font subsetting via Google Fonts

### Loading
- ✅ CSS in head (render-blocking, necessary)
- ✅ JS at end of body (non-blocking)
- ✅ Fonts preconnected
- ✅ GSAP from fast CDN
- ✅ No jQuery or heavy frameworks

### Runtime
- ✅ Gunicorn multi-worker
- ✅ Python 3.11 (fast)
- ✅ Minimal template logic
- ✅ Static file caching
- ✅ No database queries

---

## 📊 Technical Specifications

### Backend
```yaml
Language: Python 3.11
Framework: Flask 3.0.0
WSGI Server: Gunicorn 21.2.0
Template Engine: Jinja2 3.1.2
Session Library: itsdangerous 2.1.2
```

### Frontend
```yaml
HTML: HTML5 semantic
CSS: CSS3 with custom properties
JavaScript: ES6 vanilla
Animation: GSAP 3.12.4 + ScrollTrigger
Fonts: Google Fonts (Pacifico, Quicksand)
```

### Infrastructure
```yaml
Container: Docker
Orchestration: Docker Compose
Base Image: python:3.11-slim
Exposed Port: 5000
Process Manager: Gunicorn (4 workers)
```

---

## 🎯 Challenge Mechanics

### Session Flow
```
1. User visits site
   ↓
2. Flask creates session cookie
   ↓
3. Session contains: {"role": "customer"}
   ↓
4. Cookie signed with secret key
   ↓
5. User accesses /jar
   ↓
6. Flask checks role
   ↓
7. If role != "head_baker" → 403 Forbidden
```

### Exploitation Flow
```
1. Enumerate site (robots.txt)
   ↓
2. Find hidden note (bakers_note.txt)
   ↓
3. Extract secret: "snickerdoodle1987"
   ↓
4. Decode current session cookie
   ↓
5. Modify: {"role": "head_baker"}
   ↓
6. Re-sign with discovered secret
   ↓
7. Submit forged cookie
   ↓
8. Access /jar successfully
   ↓
9. Flag: COOKIES{wh0_b4k3d_th1s_c00k13}
```

---

## 📦 Deliverables Summary

### Code Files: 11
- app.py
- requirements.txt
- Dockerfile
- docker-compose.yml
- .gitignore
- 5 HTML templates
- style.css
- main.js

### Documentation: 8
- README.md
- CHALLENGE.md (player)
- SOLUTION.md (organizer)
- DEPLOYMENT.md
- PROJECT_SUMMARY.md
- QUICK_START.md
- FEATURES.md (this file)
- FILE_TREE.txt

### Scripts: 4
- solve.py
- test_challenge.py
- start.sh
- start.bat

### Total: 23 files
### Lines of Code: ~3,750

---

## ✨ Unique Selling Points

1. **🎨 Professional Design**
   - Polished bakery aesthetic
   - Smooth, non-intrusive animations
   - Responsive and accessible

2. **📚 Complete Documentation**
   - 8 comprehensive documents
   - Player and organizer versions
   - Step-by-step guides

3. **🧪 Full Test Coverage**
   - Automated test suite
   - Solve script for verification
   - Pre-deployment checklist

4. **🐳 Production Ready**
   - Docker containerized
   - Security hardened
   - Multiple deployment options

5. **♿ Accessible**
   - WCAG AA compliant
   - Keyboard navigation
   - Screen reader friendly
   - Motion preferences respected

6. **🎓 Educational**
   - Clean vulnerability
   - Progressive hints
   - Clear learning objectives
   - Real-world techniques

7. **🎯 Well-Balanced**
   - Medium difficulty
   - 20-30 minute solve time
   - Multiple skill tests
   - Satisfying progression

8. **🌐 No External Dependencies**
   - Works offline (except GSAP CDN)
   - No database needed
   - No API calls
   - Self-contained

---

## 🎉 Ready to Deploy!

```
╔══════════════════════════════════════════╗
║                                          ║
║     🍪  Cookie Jar CTF Challenge  🍪     ║
║                                          ║
║  ✅ Complete & Production-Ready          ║
║  ✅ Fully Tested & Documented            ║
║  ✅ Beautiful & Accessible               ║
║  ✅ Secure & Performant                  ║
║                                          ║
║  🚀 Ready for your CTF event!            ║
║                                          ║
╚══════════════════════════════════════════╝
```

**Happy hacking! 🍪**

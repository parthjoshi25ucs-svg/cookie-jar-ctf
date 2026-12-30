# Cookie Jar - Web CTF Challenge

🍪 **Grandma's Bakery** - A medium-difficulty web exploitation challenge for CTF competitions.

## Challenge Overview

Players must discover and exploit a weak Flask secret key to forge session cookies and access a protected resource. The challenge features a polished bakery-themed website with smooth animations, professional design, and an intentional authentication bypass vulnerability.

**Category:** Web Exploitation  
**Difficulty:** Medium  
**Flag Format:** `COOKIES{...}`

---

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.11+ (for the solve script)

### Running the Challenge

1. Build and run with Docker Compose:
```bash
docker-compose up --build
```

2. Access the challenge at: `http://localhost:5000`

3. To stop the challenge:
```bash
docker-compose down
```

### Alternative: Run Locally Without Docker

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

---

## Challenge Structure

```
cookie-jar/
├── app.py                  # Flask application
├── requirements.txt        # Python dependencies (pinned versions)
├── Dockerfile             # Container configuration
├── docker-compose.yml     # Docker Compose setup
├── templates/             # Jinja2 templates
│   ├── base.html         # Base template with navigation
│   ├── home.html         # Landing page
│   ├── menu.html         # Cookie menu
│   ├── jar.html          # Protected resource
│   └── 404.html          # Custom error page
├── static/               # Static assets
│   ├── style.css         # Complete styling
│   └── main.js           # Page transitions and utilities
├── CHALLENGE.md          # Player-facing description
├── SOLUTION.md           # Detailed solution writeup
├── solve.py              # Automated solver script
└── README.md             # This file (organizer documentation)
```

---

## Technical Details

### Vulnerability

**Type:** Insecure Session Management

The Flask application uses a predictable secret key (`snickerdoodle1987`) to sign session cookies. This allows attackers to:
1. Discover the secret through enumeration
2. Forge valid session cookies
3. Escalate privileges from `customer` to `head_baker`

### Application Routes

| Route | Description | Access |
|-------|-------------|--------|
| `/` | Home page | Public |
| `/menu` | Cookie menu listing | Public |
| `/jar` | Protected resource with flag | Requires `role=head_baker` |
| `/robots.txt` | Robots file with hints | Public |
| `/bakers_note.txt` | Hidden note revealing secret | Public (but obscured) |

### Session Cookie Structure

Flask sessions are signed using `itsdangerous.URLSafeTimedSerializer`:

```
Structure: base64(payload).timestamp.signature
Example: eyJyb2xlIjoiY3VzdG9tZXIifQ.Z3lHZA.xK8vL2wQ7hZGxY_N6rP4kF8mWjI

Decoded payload: {"role": "customer"}
Secret key: "snickerdoodle1987"
Salt: "cookie-session" (Flask default)
```

---

## Solving the Challenge

### Manual Solution Path

1. **Enumerate** the website (home, menu, jar pages)
2. **Discover** `/robots.txt` mentioning `/bakers_note.txt`
3. **Read** the baker's note revealing the weak password
4. **Identify** the Flask session cookie structure
5. **Forge** a new cookie with `role=head_baker` using the secret key
6. **Submit** the forged cookie to access `/jar`
7. **Capture** the flag

### Automated Solution

```bash
python solve.py http://localhost:5000
```

The solver script will:
- Connect to the challenge
- Forge a session cookie with `head_baker` role
- Access the protected `/jar` endpoint
- Extract and display the flag

---

## Design Features

### UI/UX

- **Theme:** Warm bakery aesthetic with cream, caramel, chocolate, and berry pink colors
- **Typography:** Pacifico (display font) + Quicksand (body text)
- **Responsive:** Mobile-first design with breakpoints
- **Accessible:** 
  - Keyboard navigation support
  - Focus indicators
  - Respects `prefers-reduced-motion`
  - Good color contrast ratios

### Animations (GSAP)

- **Home Page:**
  - Staggered headline entrance
  - Floating cookies with parallax
  - Rising steam from oven

- **Menu Page:**
  - Cards reveal on scroll
  - Cookies rotate on hover

- **Jar Page (Locked):**
  - Jar shakes
  - Lid rattles
  - Padlock bounces

- **Jar Page (Unlocked):**
  - Lid flies off
  - Particle burst (crumbs and sprinkles)
  - Flag types itself onto recipe card

- **404 Page:**
  - Broken cookie animation
  - Falling crumbs

### Inline SVG Graphics

All graphics are drawn with inline SVG:
- Cookie illustrations
- Cookie jar with lid and label
- Padlock icon
- Broken cookie for 404

No external image dependencies required.

---

## Security Considerations

### Intentional Vulnerability

The weak secret key is **intentionally insecure** for educational purposes.

### Production Protections

The challenge includes several security measures:

- Debug mode disabled
- Non-root user in Docker container
- Read-only filesystem with tmpfs for `/tmp`
- HttpOnly and SameSite cookie flags
- No flag/secret exposure in client-side code
- Security options in docker-compose

### No Unintended Vulnerabilities

The application has been reviewed to ensure:
- No SQL injection (no database)
- No XSS (all user data properly escaped by Jinja2)
- No CSRF (no state-changing forms)
- No path traversal (all routes explicitly defined)
- No SSRF (no outbound requests)
- No sensitive information leakage (except intentional hints)

---

## Customization

### Change the Flag

Set the `FLAG` environment variable:

```yaml
# docker-compose.yml
environment:
  - FLAG=COOKIES{your_custom_flag_here}
```

Or when running locally:
```bash
export FLAG="COOKIES{your_custom_flag_here}"
python app.py
```

### Change the Secret Key

Edit `app.py`:
```python
app.secret_key = "your_new_secret_key"
```

**Note:** You'll also need to update the solve script and solution documentation.

### Adjust Difficulty

**Make it easier:**
- Add more obvious hints in the baker's note
- Include the secret in HTML comments
- Make robots.txt more prominent

**Make it harder:**
- Remove the baker's note entirely
- Require brute-forcing the secret key
- Add rate limiting to slow down automated attacks
- Use a longer/more complex secret key

---

## Testing Checklist

Before deploying to players:

- [ ] Challenge builds and runs with `docker-compose up`
- [ ] All pages render correctly (/, /menu, /jar)
- [ ] Robots.txt and baker's note are accessible
- [ ] /jar returns 403 for regular sessions
- [ ] /jar returns 200 and shows flag for head_baker sessions
- [ ] solve.py successfully retrieves the flag
- [ ] Animations work (if not in reduced-motion mode)
- [ ] Mobile responsive layout functions properly
- [ ] No flag appears in client-side source code
- [ ] 404 page works for invalid routes
- [ ] Keyboard navigation works throughout

---

## Troubleshooting

### Challenge won't start

```bash
# Check if port 5000 is already in use
docker-compose down
docker-compose up --build
```

### Can't access the challenge

Ensure Docker is exposing port 5000:
```bash
docker-compose ps
# Should show 0.0.0.0:5000->5000/tcp
```

### Solve script fails

```bash
# Install required dependencies
pip install requests itsdangerous

# Verify challenge is running
curl http://localhost:5000
```

### GSAP animations not working

The CDN links should work, but if blocked:
1. Check browser console for errors
2. Verify GSAP CDN is accessible
3. Content degrades gracefully without animations

---

## Learning Outcomes

Players will learn:

1. **Web Enumeration:** Finding hidden endpoints through robots.txt
2. **Flask Sessions:** Understanding how Flask signs session cookies
3. **Cookie Manipulation:** Using tools to forge session cookies
4. **Privilege Escalation:** Exploiting weak secrets to gain elevated access
5. **Tool Usage:** Working with flask-unsign or writing custom exploit code
6. **OSINT Techniques:** Connecting clues (signature cookie + founding year)

---

## Credits

**Challenge Author:** Created for authorized CTF competitions  
**Stack:** Python Flask, Jinja2, HTML/CSS, JavaScript, GSAP  
**Theme:** Grandma's Bakery (since 1987)

---

## License

This challenge is provided for educational purposes in authorized CTF competitions. The intentional vulnerability is for learning and should never be deployed in production systems.

---

## Support

For issues or questions about running this challenge, please check:
- Docker and Docker Compose are properly installed
- Port 5000 is available
- All files are present in the directory structure
- Python dependencies are installed (for solve script)

**Flag:** `COOKIES{wh0_b4k3d_th1s_c00k13}`

Happy hacking! 🍪

# Cookie Jar - Deployment Checklist

## Pre-Deployment Checklist

### 1. Verify File Structure

Ensure all required files are present:

```
✓ app.py
✓ requirements.txt
✓ Dockerfile
✓ docker-compose.yml
✓ .gitignore
✓ templates/
  ✓ base.html
  ✓ home.html
  ✓ menu.html
  ✓ jar.html
  ✓ 404.html
✓ static/
  ✓ style.css
  ✓ main.js
✓ CHALLENGE.md (player-facing)
✓ SOLUTION.md (organizer-only)
✓ README.md (organizer documentation)
✓ solve.py
✓ test_challenge.py
✓ start.sh / start.bat
```

### 2. Configure the Flag

**Option A: Use default flag**
```
COOKIES{wh0_b4k3d_th1s_c00k13}
```

**Option B: Customize the flag**

Edit `docker-compose.yml`:
```yaml
environment:
  - FLAG=COOKIES{your_custom_flag}
```

Edit `Dockerfile`:
```dockerfile
ENV FLAG=COOKIES{your_custom_flag}
```

Update `SOLUTION.md` with the new flag.

### 3. Test Locally

```bash
# Build and start
docker-compose up --build

# Run test suite (in another terminal)
python test_challenge.py http://localhost:5000

# Test the solve script
python solve.py http://localhost:5000

# Manual testing checklist:
# [ ] Visit http://localhost:5000 - home page loads
# [ ] Check /menu - all cookies display
# [ ] Check /jar - returns 403 "Only the head_baker"
# [ ] Check /robots.txt - points to bakers_note.txt
# [ ] Check /bakers_note.txt - contains secret
# [ ] Invalid URLs show custom 404 page
# [ ] Forge cookie and access /jar - flag displays
# [ ] Animations work (if not in reduced-motion)
# [ ] Mobile responsive layout works

# Stop
docker-compose down
```

### 4. Security Review

- [ ] Debug mode is OFF (`app.debug = False`)
- [ ] Flag does NOT appear in any public endpoint HTML/JS/CSS
- [ ] Secret key does NOT appear in client-side code
- [ ] No sensitive information in error messages
- [ ] Container runs as non-root user
- [ ] No unintended vulnerabilities (XSS, SQLi, etc.)

### 5. Performance Check

- [ ] Application responds quickly (<500ms)
- [ ] Static files load correctly
- [ ] GSAP loads from CDN
- [ ] No console errors in browser
- [ ] Multiple concurrent connections work

---

## Deployment Options

### Option 1: Docker Compose (Recommended for local/small events)

```bash
# Start the challenge
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

**Access:** `http://localhost:5000` or `http://[server-ip]:5000`

### Option 2: Docker without Compose

```bash
# Build
docker build -t cookie-jar .

# Run
docker run -d -p 5000:5000 -e FLAG="COOKIES{your_flag}" --name cookie-jar cookie-jar

# Stop
docker stop cookie-jar
docker rm cookie-jar
```

### Option 3: Kubernetes (For larger events)

Create `k8s-deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: cookie-jar
spec:
  replicas: 3
  selector:
    matchLabels:
      app: cookie-jar
  template:
    metadata:
      labels:
        app: cookie-jar
    spec:
      containers:
      - name: cookie-jar
        image: cookie-jar:latest
        ports:
        - containerPort: 5000
        env:
        - name: FLAG
          value: "COOKIES{your_flag}"
---
apiVersion: v1
kind: Service
metadata:
  name: cookie-jar-service
spec:
  selector:
    app: cookie-jar
  ports:
  - protocol: TCP
    port: 80
    targetPort: 5000
  type: LoadBalancer
```

Deploy:
```bash
kubectl apply -f k8s-deployment.yaml
```

### Option 4: Cloud Platforms

**AWS ECS:**
1. Push image to ECR
2. Create ECS task definition with container
3. Create ECS service
4. Use ALB for load balancing

**Google Cloud Run:**
```bash
gcloud run deploy cookie-jar \
  --source . \
  --platform managed \
  --region us-central1 \
  --set-env-vars FLAG="COOKIES{your_flag}"
```

**Azure Container Instances:**
```bash
az container create \
  --resource-group ctf-rg \
  --name cookie-jar \
  --image cookie-jar:latest \
  --dns-name-label cookie-jar-ctf \
  --ports 5000 \
  --environment-variables FLAG="COOKIES{your_flag}"
```

---

## Scaling Considerations

### For Small Events (< 50 players)
- Single Docker container is sufficient
- 2 CPU cores, 2GB RAM
- No load balancer needed

### For Medium Events (50-200 players)
- Use Docker Compose with 2-3 replicas
- Add nginx reverse proxy for load balancing
- 4 CPU cores, 4GB RAM

### For Large Events (200+ players)
- Kubernetes with horizontal pod autoscaling
- CDN for static assets
- Database session storage (if needed)
- 8+ CPU cores, 8GB+ RAM

---

## Monitoring

### Docker Logs
```bash
docker-compose logs -f web
```

### Health Check Endpoint

Add to `app.py`:
```python
@app.route('/health')
def health():
    return {'status': 'healthy'}, 200
```

### Metrics to Monitor
- Response time (should be < 500ms)
- Error rate (should be near 0%)
- CPU usage (should be < 70%)
- Memory usage (should be < 80%)
- Number of concurrent connections

---

## Player Access

### Provide to Players

**CHALLENGE.md** - Contains:
- Challenge description
- Target URL
- Difficulty level
- Hints (progressive)

**DO NOT provide to players:**
- SOLUTION.md
- solve.py
- README.md (organizer docs)
- Source code

### Challenge Platform Integration

If using CTFd, HackTheBox, or similar:

1. **Create Challenge Entry:**
   - Title: "Cookie Jar"
   - Category: Web
   - Difficulty: Medium
   - Points: 300-400 (adjust as needed)

2. **Set Description:**
   Copy content from CHALLENGE.md

3. **Configure Hints:**
   - Hint 1 (Free): "Every good bakery has a website..."
   - Hint 2 (After time/cost): "Robots can be quite chatty..."
   - Hint 3 (After time/cost): "Flask sessions are just signed cookies..."

4. **Add Flag:**
   - Type: Static
   - Value: `COOKIES{wh0_b4k3d_th1s_c00k13}` (or your custom flag)
   - Case sensitive: Yes

---

## Troubleshooting

### Challenge Won't Start

**Issue:** Port 5000 already in use
```bash
# Find process using port
lsof -i :5000  # Mac/Linux
netstat -ano | findstr :5000  # Windows

# Change port in docker-compose.yml
ports:
  - "5001:5000"  # Use 5001 instead
```

**Issue:** Docker build fails
```bash
# Clean Docker cache
docker system prune -a
docker-compose build --no-cache
```

### Players Can't Connect

**Issue:** Firewall blocking port
```bash
# Allow port 5000
sudo ufw allow 5000/tcp  # Linux
# Or configure cloud security group
```

**Issue:** Container crashed
```bash
# Check logs
docker-compose logs web

# Restart
docker-compose restart web
```

### Flag Not Displaying

**Issue:** JavaScript not loading
- Check browser console for GSAP errors
- Verify CDN is accessible
- Content degrades gracefully

**Issue:** Wrong flag environment variable
```bash
# Check current flag
docker-compose exec web env | grep FLAG

# Update flag
docker-compose down
# Edit docker-compose.yml
docker-compose up -d
```

---

## Post-Event

### Cleanup

```bash
# Stop and remove containers
docker-compose down

# Remove images
docker rmi cookie-jar

# Remove volumes (if any)
docker volume prune
```

### Collect Statistics

Track from logs:
- Number of unique IPs
- Number of successful solves
- Average time to solve
- Most common stuck points

### Feedback Collection

Ask players:
- Was the difficulty appropriate?
- Were hints helpful?
- Was the UI/theme enjoyable?
- Any technical issues?
- Suggestions for improvement

---

## Support Contacts

For deployment issues:
- Check README.md for troubleshooting
- Review SOLUTION.md for expected behavior
- Run test_challenge.py to verify functionality

---

## Quick Commands Reference

```bash
# Start challenge
docker-compose up -d

# View logs
docker-compose logs -f

# Test challenge
python test_challenge.py http://localhost:5000

# Solve challenge
python solve.py http://localhost:5000

# Stop challenge
docker-compose down

# Rebuild after changes
docker-compose up --build -d

# Access container shell
docker-compose exec web /bin/sh
```

---

## Final Pre-Launch Checklist

- [ ] Flag is configured correctly
- [ ] Test suite passes (test_challenge.py)
- [ ] Solve script works (solve.py)
- [ ] Manual testing completed
- [ ] All pages accessible
- [ ] Animations working
- [ ] Mobile responsive
- [ ] No flag leakage in public pages
- [ ] Documentation prepared for players
- [ ] Monitoring setup (if applicable)
- [ ] Backup plan ready
- [ ] Support contact available

---

**Launch Status: READY**

Good luck with your CTF event! 🍪

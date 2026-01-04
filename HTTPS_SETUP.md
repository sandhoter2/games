# HTTPS Hosting Setup

## ✅ Local HTTPS Development (Current Setup)

Your Django server is now running with HTTPS using self-signed SSL certificates.

### Access Points

- **HTTPS URL:** https://localhost:8000/ or https://127.0.0.1:8000/
- **Admin Panel:** https://localhost:8000/admin/
- **Game Page:** https://localhost:8000/game/
- **API:** https://localhost:8000/api/

### Start HTTPS Server

```bash
# Method 1: Using runserver_plus (Current)
.venv/bin/python manage.py runserver_plus --cert-file cert.pem --key-file key.pem

# Method 2: Regular HTTP (for development without camera)
.venv/bin/python manage.py runserver
```

### Important Notes

1. **Browser Warning:** You'll see a security warning because the certificate is self-signed.
   - Click "Advanced" → "Proceed to localhost (unsafe)" to continue
   - This is normal for local development

2. **Camera Access:** HTTPS is required for:
   - Camera access on mobile devices
   - MediaPipe pose detection
   - Face authentication features

3. **Certificate Files:**
   - `cert.pem` - SSL certificate (365 days valid)
   - `key.pem` - Private key

---

## 🌐 Production HTTPS Options

For production deployment, choose one of these options:

### Option 1: Ngrok (Easiest for Testing)

**Best for:** Quick testing with real HTTPS on mobile devices

```bash
# Install ngrok
brew install ngrok  # macOS
# or download from https://ngrok.com/

# Start Django (regular HTTP)
.venv/bin/python manage.py runserver

# In another terminal
ngrok http 8000
```

**Result:** Get a public HTTPS URL like `https://abc123.ngrok.io`

**Pros:**
- Instant HTTPS
- Works on mobile devices
- No server setup needed

**Cons:**
- Temporary URLs (changes on restart)
- Free tier has limitations

---

### Option 2: Deploy to Heroku

**Best for:** Small to medium production apps

```bash
# Install Heroku CLI
brew tap heroku/brew && brew install heroku  # macOS

# Prepare for deployment
pip freeze > requirements.txt
echo "web: gunicorn motion_fighter_backend.wsgi" > Procfile

# Install gunicorn
pip install gunicorn
pip freeze > requirements.txt

# Create Heroku app
heroku create your-app-name

# Set environment variables
heroku config:set DEBUG=False
heroku config:set DJANGO_SECRET_KEY="your-secret-key"

# Deploy
git push heroku main
```

**Automatic HTTPS:** Heroku provides free SSL certificates

---

### Option 3: DigitalOcean/AWS with Let's Encrypt

**Best for:** Full control and production use

**Steps:**
1. Deploy Django to a VPS (DigitalOcean, AWS, etc.)
2. Use Nginx as reverse proxy
3. Install Let's Encrypt SSL certificate (free, auto-renews)

**Sample Nginx configuration:**

```nginx
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl;
    server_name yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /path/to/staticfiles/;
    }

    location /media/ {
        alias /path/to/media/;
    }
}
```

---

### Option 4: Vercel/Railway (Modern Platform)

**Best for:** Quick deployment with zero configuration

**Railway:**
```bash
# Install Railway CLI
npm install -g @railway/cli

# Deploy
railway init
railway up
```

**Vercel:** (Works with Django via serverless functions)
- Connect GitHub repo
- Auto-deploys on push
- Free SSL included

---

## 🔒 Security Checklist for Production

Before deploying to production:

### Update settings.py

```python
# Production settings
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# Security
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# HSTS (only enable after testing HTTPS)
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```

### Use Environment Variables

```bash
# Never commit secrets to git!
export DJANGO_SECRET_KEY="generate-new-secret-key"
export DATABASE_URL="postgres://..."
export GOOGLE_CLIENT_ID="your-id"
export GOOGLE_CLIENT_SECRET="your-secret"
```

### Use PostgreSQL

```python
# Install psycopg2
pip install psycopg2-binary

# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': '5432',
    }
}
```

### Collect Static Files

```bash
python manage.py collectstatic --noinput
```

---

## 📱 Mobile Testing with Local HTTPS

To test on mobile devices with your local HTTPS:

### Method 1: Find Your Local IP

```bash
# macOS/Linux
ifconfig | grep "inet " | grep -v 127.0.0.1

# Example output: 192.168.1.100
```

Start server on all interfaces:
```bash
.venv/bin/python manage.py runserver_plus 0.0.0.0:8000 --cert-file cert.pem --key-file key.pem
```

Access from mobile: `https://192.168.1.100:8000`

**Note:** You'll need to accept the security warning on mobile too.

### Method 2: Use Ngrok (Recommended)

Much easier for mobile testing - no security warnings!

---

## 🎯 Recommended Approach

**For Development:**
- Use `runserver_plus` with SSL certificates (current setup)
- Or use ngrok for mobile testing

**For Production:**
- **Small projects:** Heroku or Railway (easiest)
- **Medium projects:** DigitalOcean + Let's Encrypt
- **Large projects:** AWS/GCP with proper infrastructure

---

## 🚀 Quick Commands

```bash
# Local HTTPS
.venv/bin/python manage.py runserver_plus --cert-file cert.pem --key-file key.pem

# Local HTTP
.venv/bin/python manage.py runserver

# Ngrok tunnel
ngrok http 8000

# Check HTTPS connection
curl -k https://localhost:8000/
```

---

## 📞 Current Status

✅ HTTPS server running at: **https://localhost:8000/**

✅ SSL certificates created and valid for 365 days

✅ Ready for camera and pose detection features

✅ Safe for local development and testing

---

**Note:** For production, always use proper SSL certificates (Let's Encrypt is free) and follow security best practices.

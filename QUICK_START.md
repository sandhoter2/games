# 🚀 Quick Start Guide - Motion Fighter Django Backend

## ✅ Project Status

Your Django project is **FULLY SET UP** and ready to use!

---

## 🎯 What's Already Done

✅ Django project created
✅ 5 apps configured (users, profiles, game_history, face_auth, api)
✅ Database models created
✅ Migrations applied
✅ Superuser created
✅ REST API endpoints configured
✅ Admin panel ready
✅ Templates created
✅ Google SSO configured (needs credentials)

---

## 🔐 Login Credentials

### Superuser (Admin Access)
- **Email:** vijay.tibco33@gmail.com
- **Password:** superuser@123
- **Access:** http://localhost:8000/admin/

---

## ▶️ Start the Server (3 Steps)

### Step 1: Activate Virtual Environment
```bash
source .venv/bin/activate
```

### Step 2: Start Django Server
```bash
.venv/bin/python manage.py runserver
```

### Step 3: Open in Browser
```
Main Site:    http://localhost:8000/
Admin Panel:  http://localhost:8000/admin/
Game:         http://localhost:8000/game/
API Docs:     See README.md
```

---

## 🎮 Test the Application

### 1. Access Admin Panel
1. Go to http://localhost:8000/admin/
2. Login with superuser credentials
3. Explore:
   - Users
   - Profiles (auto-created)
   - Game Sessions
   - Face Auth Settings

### 2. Test the Game
1. Go to http://localhost:8000/game/
2. Click "ENABLE CAMERA"
3. Grant camera permissions
4. Play the game!

### 3. Test the API
```bash
# Get JWT token
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"email":"vijay.tibco33@gmail.com","password":"superuser@123"}'

# Get profile
curl -X GET http://localhost:8000/api/profiles/me/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## 📁 Project Files Overview

```
📂 motion-fighter-backend/
│
├── 📄 README.md                    ← Full documentation
├── 📄 PROJECT_NAVIGATION.md        ← How to read the codebase
├── 📄 QUICK_START.md              ← This file
│
├── 📂 motion_fighter_backend/      ← Settings & config
│   ├── settings.py                ← Main configuration
│   └── urls.py                    ← URL routing
│
├── 📂 users/                       ← User management
│   ├── models.py                  ← CustomUser model
│   ├── serializers.py             ← API serializers
│   ├── views.py                   ← API views
│   ├── admin.py                   ← Admin config
│   └── urls.py                    ← URL patterns
│
├── 📂 profiles/                    ← User profiles
│   ├── models.py                  ← UserProfile with stats
│   └── ...                        ← Same structure
│
├── 📂 game_history/                ← Game tracking
│   ├── models.py                  ← GameSession, RoundHistory
│   └── ...
│
├── 📂 face_auth/                   ← Face authentication
│   ├── models.py                  ← FaceEncoding, settings
│   └── ...
│
├── 📂 api/                         ← Main game views
│   ├── views.py                   ← Frontend views
│   └── urls.py
│
├── 📂 templates/                   ← HTML files
│   ├── index.html                 ← Landing page
│   └── game.html                  ← Game page
│
└── 📄 db.sqlite3                   ← Database
```

---

## 🔌 API Endpoints Summary

### Authentication
```
POST   /api/auth/registration/     # Register
POST   /api/auth/login/            # Login
POST   /api/auth/logout/           # Logout
POST   /api/token/                 # Get JWT
POST   /api/token/refresh/         # Refresh token
GET    /accounts/google/login/     # Google SSO
```

### Users & Profiles
```
GET    /api/users/me/              # Current user
GET    /api/profiles/me/           # Current profile
PATCH  /api/profiles/me/           # Update profile
GET    /api/profiles/leaderboard/  # Top players
```

### Game
```
GET    /api/game/sessions/         # List sessions
POST   /api/game/sessions/         # Create session
GET    /api/game/sessions/my/      # My sessions
GET    /api/game/leaderboard/      # Rankings
```

### Face Auth
```
GET    /api/face-auth/encodings/   # List encodings
POST   /api/face-auth/encodings/   # Create encoding
POST   /api/face-auth/verify/      # Verify face
GET    /api/face-auth/settings/    # Get settings
```

---

## 🎨 Frontend Pages

### Landing Page (`/`)
- Login options
- Google SSO button
- Play as guest
- Registration link

### Game Page (`/game/`)
- Full boxing game
- Pose detection with MediaPipe
- Touch/keyboard controls
- Game statistics tracking

---

## 🛠️ Common Tasks

### Create a New User
```bash
.venv/bin/python manage.py shell
>>> from users.models import CustomUser
>>> user = CustomUser.objects.create_user(
...     email='test@example.com',
...     password='testpass123',
...     first_name='Test',
...     last_name='User'
... )
>>> user.profile  # Auto-created!
```

### View Database Data
```bash
.venv/bin/python manage.py shell
>>> from users.models import CustomUser
>>> CustomUser.objects.all()
>>> from profiles.models import UserProfile
>>> UserProfile.objects.filter(total_games_played__gt=0)
```

### Create Test Game Session
```bash
.venv/bin/python manage.py shell
>>> from game_history.models import GameSession
>>> from users.models import CustomUser
>>> user = CustomUser.objects.first()
>>> session = GameSession.objects.create(
...     user=user,
...     result='win',
...     total_score=1500,
...     rounds_played=3,
...     knockout=True
... )
>>> user.profile.update_stats(won=True, score=1500, knockout=True)
```

---

## 🔧 Configuration

### Google SSO Setup (Optional)

1. **Get Google OAuth Credentials:**
   - Visit https://console.cloud.google.com/
   - Create OAuth 2.0 credentials
   - Add redirect URI: `http://localhost:8000/accounts/google/login/callback/`

2. **Set Environment Variables:**
   ```bash
   export GOOGLE_CLIENT_ID="your-client-id"
   export GOOGLE_CLIENT_SECRET="your-client-secret"
   ```

3. **Restart Server**

### HTTPS Setup (For Camera on Mobile)

Already configured! Just run:
```bash
.venv/bin/python manage.py runserver_plus --cert-file cert.pem --key-file key.pem
```

Or use the existing Flask HTTPS setup.

---

## 📚 Documentation

- **README.md** - Complete API documentation
- **PROJECT_NAVIGATION.md** - How to read the codebase
- **This file** - Quick reference

---

## ⚡ Development Workflow

### 1. Make Changes
Edit files in any app folder

### 2. If Models Changed
```bash
.venv/bin/python manage.py makemigrations
.venv/bin/python manage.py migrate
```

### 3. Test
```bash
# Run server
.venv/bin/python manage.py runserver

# Test in browser or with curl
```

### 4. Check Admin Panel
http://localhost:8000/admin/

---

## 🐛 Troubleshooting

### Server Won't Start
```bash
# Check for port conflicts
lsof -i :8000
kill -9 <PID>

# Or use different port
.venv/bin/python manage.py runserver 8080
```

### Migration Errors
```bash
# Reset migrations (CAUTION: loses data)
rm -rf */migrations/0*.py
rm db.sqlite3
.venv/bin/python manage.py makemigrations
.venv/bin/python manage.py migrate
.venv/bin/python create_superuser.py
```

### Import Errors
```bash
# Reinstall dependencies
.venv/bin/pip install -r requirements.txt
```

---

## ✨ Features Implemented

✅ Email/Password Authentication
✅ JWT Token Authentication
✅ Google SSO (needs credentials)
✅ User Profiles with Stats
✅ Game Session Tracking
✅ Round-by-Round History
✅ Leaderboard System
✅ Face Authentication Models
✅ Admin Panel
✅ REST API
✅ CORS Support
✅ Auto Profile Creation
✅ Auto Stats Update

---

## 🚧 TODO Items

⚠️ Implement face verification logic in `face_auth/views.py:39-44`
⚠️ Add Google OAuth credentials
⚠️ Add unit tests
⚠️ Deploy to production

---

## 📞 Need Help?

1. Check **README.md** for detailed docs
2. Check **PROJECT_NAVIGATION.md** for code structure
3. Use Django shell to debug
4. Check admin panel for data
5. Read error messages carefully

---

## 🎉 You're All Set!

Your Django backend is ready. Start the server and start building!

```bash
.venv/bin/python manage.py runserver
```

Then visit: http://localhost:8000/

Happy coding! 🚀

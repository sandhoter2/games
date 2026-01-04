# Motion Fighter - Django Backend

A comprehensive Django-based backend for the Motion Fighter pose-based boxing game with REST APIs, user management, face authentication, and Google SSO.

## 🏗️ Project Structure

```
motion-fighter-backend/
├── motion_fighter_backend/    # Main project settings
│   ├── settings.py            # Django settings
│   ├── urls.py                # Main URL configuration
│   └── wsgi.py                # WSGI configuration
│
├── users/                     # User management app
│   ├── models.py              # CustomUser model
│   ├── serializers.py         # User serializers
│   ├── views.py               # User views
│   ├── admin.py               # User admin
│   └── urls.py                # User URLs
│
├── profiles/                  # User profiles app
│   ├── models.py              # UserProfile model with game stats
│   ├── serializers.py         # Profile serializers
│   ├── views.py               # Profile views
│   ├── admin.py               # Profile admin
│   └── urls.py                # Profile URLs
│
├── game_history/              # Game history tracking
│   ├── models.py              # GameSession, RoundHistory, Leaderboard
│   ├── serializers.py         # Game serializers
│   ├── views.py               # Game views
│   ├── admin.py               # Game admin
│   └── urls.py                # Game URLs
│
├── face_auth/                 # Face authentication
│   ├── models.py              # FaceEncoding, FaceAuthSettings
│   ├── serializers.py         # Face auth serializers
│   ├── views.py               # Face auth views
│   ├── admin.py               # Face auth admin
│   └── urls.py                # Face auth URLs
│
├── api/                       # Main game API
│   ├── views.py               # Game frontend views
│   └── urls.py                # Game URLs
│
├── templates/                 # HTML templates
│   ├── index.html             # Landing page
│   └── game.html              # Game page
│
├── static/                    # Static files (CSS, JS, images)
├── media/                     # User-uploaded files
│
├── db.sqlite3                 # SQLite database
├── manage.py                  # Django management script
└── requirements.txt           # Python dependencies
```

## 📊 Database Schema

### Users App
- **CustomUser**: Email-based authentication, face auth enabled flag

### Profiles App
- **UserProfile**: User statistics, preferences, skill level

### Game History App
- **GameSession**: Individual game sessions with detailed stats
- **RoundHistory**: Round-by-round tracking
- **Leaderboard**: Time-based rankings

### Face Auth App
- **FaceEncoding**: Stored face landmarks (MediaPipe)
- **FaceAuthAttempt**: Authentication attempt logging
- **FaceAuthSettings**: Per-user face auth configuration

## 🚀 Getting Started

### 1. Installation

```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies (already done)
pip install django djangorestframework django-allauth pillow dj-rest-auth djangorestframework-simplejwt django-cors-headers requests

# Setup is complete!
```

### 2. Database Setup

```bash
# Migrations already run!
.venv/bin/python manage.py makemigrations
.venv/bin/python manage.py migrate
```

### 3. Create Superuser

```bash
# Superuser already created!
Email: vijay.tibco33@gmail.com
Password: superuser@123
```

### 4. Run the Server

```bash
# Development server
.venv/bin/python manage.py runserver

# With HTTPS (for camera access)
.venv/bin/python manage.py runserver_plus --cert-file cert.pem --key-file key.pem

# Access the application
http://localhost:8000           # Landing page
http://localhost:8000/admin/    # Admin panel
http://localhost:8000/game/     # Game page
```

## 🔌 API Endpoints

### Authentication
```
POST   /api/auth/registration/           # Register new user
POST   /api/auth/login/                  # Login
POST   /api/auth/logout/                 # Logout
POST   /api/token/                       # Get JWT token
POST   /api/token/refresh/               # Refresh JWT token
GET    /api/auth/social/google/          # Google SSO login
```

### Users
```
GET    /api/users/me/                    # Get current user
PATCH  /api/users/me/                    # Update current user
GET    /api/users/<id>/                  # Get user by ID
```

### Profiles
```
GET    /api/profiles/me/                 # Get current user's profile
PATCH  /api/profiles/me/                 # Update profile
GET    /api/profiles/<id>/               # Get profile by ID
GET    /api/profiles/leaderboard/        # Get top profiles
```

### Game History
```
GET    /api/game/sessions/               # List all game sessions
POST   /api/game/sessions/               # Create new game session
GET    /api/game/sessions/<id>/          # Get session details
GET    /api/game/sessions/my/            # Get my game sessions
GET    /api/game/leaderboard/            # Get leaderboard
```

### Face Authentication
```
GET    /api/face-auth/encodings/         # List face encodings
POST   /api/face-auth/encodings/         # Create face encoding
DELETE /api/face-auth/encodings/<id>/    # Delete encoding
POST   /api/face-auth/verify/            # Verify face
GET    /api/face-auth/settings/          # Get face auth settings
PATCH  /api/face-auth/settings/          # Update settings
```

## 🔐 Authentication Methods

### 1. Email/Password
- Register at `/api/auth/registration/`
- Login at `/api/auth/login/`
- Uses JWT tokens for API access

### 2. Google SSO
- Click "Login with Google" button
- Configured in settings.py
- Requires Google OAuth credentials

### 3. Face Authentication
- Upload face encodings via API
- Verify face using MediaPipe landmarks
- Optional for login and game start

## 🎮 Game Integration

### Starting a Game Session

```javascript
// Create new game session
fetch('/api/game/sessions/', {
    method: 'POST',
    headers: {
        'Authorization': 'Bearer ' + token,
        'Content-Type': 'application/json'
    },
    body: JSON.stringify({
        camera_used: true,
        pose_detection_used: true
    })
})
.then(response => response.json())
.then(session => {
    console.log('Game session created:', session.id);
});
```

### Ending a Game Session

```javascript
// Update game session with results
fetch(`/api/game/sessions/${sessionId}/`, {
    method: 'PATCH',
    headers: {
        'Authorization': 'Bearer ' + token,
        'Content-Type': 'application/json'
    },
    body: JSON.stringify({
        result: 'win',
        total_score: 1500,
        rounds_played: 3,
        rounds_won: 2,
        knockout: true,
        total_punches: 45,
        hits_landed: 30
    })
})
.then(response => response.json())
.then(session => {
    console.log('Game session updated');
    // Profile stats are automatically updated via signals
});
```

## 👤 User Profile Auto-Update

The profile statistics are automatically updated using Django signals when:
- A game session is completed
- Profile `update_stats()` method is called

Stats tracked:
- Total games played
- Win/loss record
- Knockout count
- Highest score
- Win streak
- Skill level (auto-updated based on performance)

## 📱 Face Authentication Flow

### 1. Enroll Face

```javascript
// Capture face using MediaPipe
const landmarks = captureFaceLandmarks();

// Create face encoding
fetch('/api/face-auth/encodings/', {
    method: 'POST',
    headers: {
        'Authorization': 'Bearer ' + token,
        'Content-Type': 'application/json'
    },
    body: JSON.stringify({
        encoding_data: JSON.stringify(landmarks),
        label: 'Front view'
    })
});
```

### 2. Verify Face

```javascript
// Verify face for authentication
const landmarks = captureFaceLandmarks();

fetch('/api/face-auth/verify/', {
    method: 'POST',
    headers: {
        'Authorization': 'Bearer ' + token,
        'Content-Type': 'application/json'
    },
    body: JSON.stringify({
        encoding_data: JSON.stringify(landmarks)
    })
})
.then(response => response.json())
.then(result => {
    if (result.verified) {
        console.log('Face verified!');
    }
});
```

## 🔧 Admin Panel

Access the admin panel at `http://localhost:8000/admin/`

**Superuser Credentials:**
- Email: vijay.tibco33@gmail.com
- Password: superuser@123

Admin features:
- User management
- Profile statistics
- Game session tracking
- Face encoding management
- Leaderboard management

## 🌐 Google SSO Setup

To enable Google SSO:

1. Create Google OAuth credentials at https://console.cloud.google.com/
2. Add authorized redirect URIs:
   ```
   http://localhost:8000/accounts/google/login/callback/
   https://yourdomain.com/accounts/google/login/callback/
   ```
3. Set environment variables:
   ```bash
   export GOOGLE_CLIENT_ID="your-client-id"
   export GOOGLE_CLIENT_SECRET="your-client-secret"
   ```
4. Restart the server

## 🔒 Security Features

- HTTPS support with SSL certificates
- JWT token authentication
- Face authentication with lockout protection
- CORS configuration for API access
- Session security settings
- Password validation
- CSRF protection

## 📈 Leaderboard System

Leaderboards are generated for different periods:
- Daily
- Weekly
- Monthly
- All-time

Rankings are based on:
- Total score
- Games played
- Win rate

## 🧪 Testing the API

### Using curl

```bash
# Register
curl -X POST http://localhost:8000/api/auth/registration/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123","password_confirm":"testpass123"}'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}'

# Get profile
curl -X GET http://localhost:8000/api/profiles/me/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### Using Python requests

```python
import requests

# Register
response = requests.post('http://localhost:8000/api/auth/registration/', json={
    'email': 'test@example.com',
    'password': 'testpass123',
    'password_confirm': 'testpass123'
})

# Login
response = requests.post('http://localhost:8000/api/auth/login/', json={
    'email': 'test@example.com',
    'password': 'testpass123'
})
token = response.json()['access']

# Get profile
response = requests.get('http://localhost:8000/api/profiles/me/', headers={
    'Authorization': f'Bearer {token}'
})
profile = response.json()
```

## 📝 Next Steps

1. **Configure Google SSO** - Add your OAuth credentials
2. **Implement Face Verification** - Complete the face matching algorithm in `face_auth/views.py`
3. **Add More Game Modes** - Extend game session tracking
4. **Deploy to Production** - Use PostgreSQL, configure HTTPS, set DEBUG=False
5. **Add Tests** - Create unit and integration tests

## 🤝 Contributing

This is a learning project. Feel free to extend and modify as needed!

## 📄 License

This project is for educational purposes.
# games
# games
# games

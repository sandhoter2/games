# 🧭 Motion Fighter Project Navigation Guide

## How to Read and Navigate This Project

This guide will help you understand the project structure and navigate through the codebase effectively.

---

## 📂 Understanding the Directory Structure

### Top-Level Organization

```
motion-fighter-backend/
├── motion_fighter_backend/  ← Project configuration
├── users/                   ← User authentication & management
├── profiles/                ← User profiles & statistics
├── game_history/            ← Game session tracking
├── face_auth/               ← Face authentication
├── api/                     ← Main game frontend
├── templates/               ← HTML templates
├── static/                  ← CSS, JS, images
└── media/                   ← User uploads
```

**Rule of Thumb:**
- **Apps** (users, profiles, etc.) = Feature modules
- **Project folder** (motion_fighter_backend) = Settings & configuration
- **Templates/Static** = Frontend files

---

## 🔍 How to Read Each App

Every Django app follows the same structure:

### 1. Start with `models.py`
**What it is:** Database structure (tables)
**Read first:** Understand what data you're working with

Example flow for `profiles` app:
```
profiles/models.py
└─ UserProfile
   ├─ Fields: total_games_played, total_wins, etc.
   ├─ Methods: update_stats(), win_rate, etc.
   └─ Signals: Auto-create profile when user is created
```

### 2. Then `serializers.py`
**What it is:** Data conversion (Python ↔ JSON)
**Tells you:** What data can be sent/received via API

```
profiles/serializers.py
└─ UserProfileSerializer
   ├─ Fields to expose in API
   ├─ Read-only fields
   └─ Custom validations
```

### 3. Next `views.py`
**What it is:** Business logic & API endpoints
**Shows:** What actions users can perform

```
profiles/views.py
└─ MyProfileView
   ├─ GET: Retrieve profile
   ├─ PATCH: Update profile
   └─ Permission: IsAuthenticated
```

### 4. Check `urls.py`
**What it is:** URL routing
**Maps:** URLs to views

```
profiles/urls.py
└─ /api/profiles/me/ → MyProfileView
```

### 5. Finally `admin.py`
**What it is:** Admin panel configuration
**For:** Managing data through Django admin

---

## 🎯 Reading Path by Use Case

### Use Case 1: "I want to understand user authentication"

**Reading Order:**
1. `users/models.py` → CustomUser model
2. `motion_fighter_backend/settings.py` → AUTH_USER_MODEL, AUTHENTICATION_BACKENDS
3. `users/serializers.py` → UserSerializer, UserRegistrationSerializer
4. `users/views.py` → CurrentUserView
5. `users/urls.py` → URL mappings
6. `motion_fighter_backend/urls.py` → /api/auth/* routes

**Key Files:**
- `users/models.py:30-59` (CustomUser class)
- `motion_fighter_backend/settings.py:91` (AUTH_USER_MODEL setting)

---

### Use Case 2: "How does game history tracking work?"

**Reading Order:**
1. `game_history/models.py` → GameSession, RoundHistory models
2. `game_history/serializers.py` → How data is formatted
3. `game_history/views.py` → GameSessionListCreateView
4. `profiles/models.py:70-97` → update_stats() method
5. `game_history/admin.py` → Admin interface

**Key Concepts:**
- GameSession stores overall game data
- RoundHistory stores individual round data (FK to GameSession)
- Profile stats auto-update via signals

---

### Use Case 3: "How does face authentication work?"

**Reading Order:**
1. `face_auth/models.py` → FaceEncoding, FaceAuthSettings
2. `face_auth/views.py:33-44` → FaceVerifyView (TODO: needs implementation)
3. `users/models.py:38` → is_face_auth_enabled flag
4. `face_auth/serializers.py` → API data format

**Implementation Status:**
- ✅ Database models created
- ✅ API endpoints created
- ⚠️ Face verification logic NOT implemented (see TODO)

---

### Use Case 4: "How do I add a new API endpoint?"

**Step-by-Step:**

1. **Define the model** (if needed)
   ```python
   # app/models.py
   class MyModel(models.Model):
       field1 = models.CharField(max_length=100)
   ```

2. **Create a serializer**
   ```python
   # app/serializers.py
   class MyModelSerializer(serializers.ModelSerializer):
       class Meta:
           model = MyModel
           fields = '__all__'
   ```

3. **Create a view**
   ```python
   # app/views.py
   class MyModelView(generics.ListCreateAPIView):
       queryset = MyModel.objects.all()
       serializer_class = MyModelSerializer
   ```

4. **Add URL**
   ```python
   # app/urls.py
   path('mymodel/', views.MyModelView.as_view())
   ```

5. **Run migrations** (if you modified models)
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

---

## 🗺️ Data Flow Diagrams

### User Registration Flow

```
Client
  │
  ├─ POST /api/auth/registration/
  │     ↓
  │  users/serializers.py (UserRegistrationSerializer)
  │     ↓
  │  Validate data
  │     ↓
  │  users/models.py (CustomUser.objects.create_user)
  │     ↓
  │  profiles/models.py (Signal creates UserProfile)
  │     ↓
  │  Return user data + JWT token
  │
  ←─ Response: {user, token}
```

### Game Session Flow

```
Client (Game Page)
  │
  ├─ POST /api/game/sessions/ (Start game)
  │     ↓
  │  game_history/views.py (GameSessionListCreateView)
  │     ↓
  │  Create GameSession (status: in_progress)
  │     ↓
  │  Return session_id
  │
  ├─ [User plays game...]
  │
  ├─ PATCH /api/game/sessions/{id}/ (End game)
  │     ↓
  │  Update GameSession (result, score, etc.)
  │     ↓
  │  profiles/models.py:70 (update_stats called)
  │     ↓
  │  Update UserProfile (wins, score, streak)
  │     ↓
  │  Return updated session
  │
  ←─ Response: {session, profile_updated}
```

---

## 🔑 Key Concepts

### 1. Signals (Auto-Actions)

**Location:** `profiles/models.py:100-111`

```python
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
```

**What it does:** Automatically creates a profile when a user is created

**Where used:**
- profiles/models.py (create/save profile)

---

### 2. Permissions

**Types:**
- `AllowAny` - No authentication required
- `IsAuthenticated` - Must be logged in
- `IsAuthenticatedOrReadOnly` - Read public, write requires auth

**Example:**
```python
# profiles/views.py:10
class MyProfileView(generics.RetrieveUpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
```

---

### 3. Serializers (Data Transformation)

**Purpose:** Convert between Python objects and JSON

**Types:**
- `ModelSerializer` - Auto-generates from model
- Custom fields with `SerializerMethodField`
- Nested serializers for related objects

**Example:**
```python
# users/serializers.py:9
class UserSerializer(serializers.ModelSerializer):
    profile = serializers.SerializerMethodField()  # Nested data
```

---

## 🧩 Common Patterns in This Project

### Pattern 1: OneToOne Relationship
```
User (users/models.py)
  └─ has one UserProfile (profiles/models.py)
       └─ has one FaceAuthSettings (face_auth/models.py)
```

### Pattern 2: ForeignKey Relationship
```
User
  └─ has many GameSessions
       └─ each has many RoundHistory
```

### Pattern 3: Auto-Update Pattern
```
GameSession created/updated
  ↓
Profile.update_stats() called
  ↓
Profile statistics updated
  ↓
Skill level auto-adjusted
```

---

## 📖 Reading Tips

### When exploring a new feature:

1. **Start with models** - Understand the data
2. **Check serializers** - See what's exposed
3. **Look at views** - Understand the logic
4. **Trace URLs** - See how it's accessed
5. **Check admin** - See how it's managed

### When debugging:

1. **Check the terminal** - Django error messages
2. **Look at the traceback** - Follow the file path
3. **Check migrations** - Database schema issues
4. **Verify URL patterns** - Routing problems
5. **Test in admin panel** - Data issues

### When adding features:

1. **Find similar feature** - Copy the pattern
2. **Modify models** - Add new fields
3. **Update serializers** - Expose new data
4. **Create/modify views** - Add logic
5. **Add URLs** - Make it accessible

---

## 🎓 Learning Resources

### Django Concepts Used:

- **Models:** Database structure
- **Views:** Business logic (Class-based views)
- **Serializers:** Data transformation (Django REST Framework)
- **URLs:** Routing
- **Signals:** Auto-actions
- **Admin:** Data management interface
- **Middleware:** Request/response processing
- **Authentication:** User management

### Django REST Framework Concepts:

- **GenericViews:** ListCreateAPIView, RetrieveUpdateAPIView
- **Permissions:** IsAuthenticated, AllowAny
- **Serializers:** ModelSerializer, SerializerMethodField
- **Viewsets:** (Not used in this project, but commonly seen)

---

## 🚀 Quick Reference

### Run Commands
```bash
# Start server
.venv/bin/python manage.py runserver

# Make migrations
.venv/bin/python manage.py makemigrations

# Apply migrations
.venv/bin/python manage.py migrate

# Create superuser
.venv/bin/python create_superuser.py

# Django shell
.venv/bin/python manage.py shell
```

### Important Files
```
settings.py          - Project configuration
urls.py              - URL routing
models.py            - Database structure
views.py             - Business logic
serializers.py       - API data format
admin.py             - Admin panel config
```

### Common Locations
```
Admin Panel:    http://localhost:8000/admin/
API Root:       http://localhost:8000/api/
Game:           http://localhost:8000/game/
Documentation:  This file! :)
```

---

## 💡 Pro Tips

1. **Use Django shell for testing:**
   ```bash
   python manage.py shell
   >>> from users.models import CustomUser
   >>> user = CustomUser.objects.get(email='vijay.tibco33@gmail.com')
   >>> user.profile.total_games_played
   ```

2. **Check model relationships:**
   ```python
   # In Django shell
   >>> user.profile                    # OneToOne
   >>> user.game_sessions.all()        # ForeignKey reverse
   >>> user.face_encodings.count()     # ForeignKey reverse
   ```

3. **Use admin panel for quick data inspection:**
   - Go to http://localhost:8000/admin/
   - Browse all models
   - Filter, search, and edit data

4. **Read error messages carefully:**
   - They usually tell you exactly what's wrong
   - Include file path and line number
   - Google the error for solutions

---

## 🎯 Next Steps

Now that you understand the structure:

1. **Explore the Admin Panel** - See the data models in action
2. **Test the API** - Use curl or Postman
3. **Modify a Feature** - Start with something small
4. **Add Your Own Feature** - Follow the patterns
5. **Read Django Docs** - https://docs.djangoproject.com/

---

**Questions? Check:**
- README.md - Overview and API documentation
- settings.py - Configuration
- Admin panel - Data structure
- Django docs - Concepts and best practices

Happy coding! 🚀

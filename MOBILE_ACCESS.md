# 📱 Mobile Device Access Guide

## ✅ Server is Running

Your server is now accessible from mobile devices on the same WiFi network!

### 🔗 Access URLs

**From Mobile Device:**
- **Main URL:** `https://192.168.1.121:8000/`
- **Game Page:** `https://192.168.1.121:8000/game/`
- **Admin Panel:** `https://192.168.1.121:8000/admin/`

**From Computer:**
- `https://localhost:8000/`
- `https://127.0.0.1:8000/`
- `https://192.168.1.121:8000/` (also works)

---

## 📝 Steps to Access from Mobile

### 1. Connect to Same WiFi
Make sure your mobile device is on the **same WiFi network** as your computer.

### 2. Open Browser on Mobile
Use Chrome, Safari, or any modern browser.

### 3. Enter URL
Type in browser: `https://192.168.1.121:8000/`

### 4. Accept Certificate Warning

**On iOS (Safari/Chrome):**
1. You'll see "This Connection is Not Private" or similar
2. Tap "Show Details" or "Advanced"
3. Tap "Visit This Website" or "Proceed to 192.168.1.121 (unsafe)"

**On Android (Chrome):**
1. You'll see "Your connection is not private"
2. Tap "Advanced"
3. Tap "Proceed to 192.168.1.121 (unsafe)"

**Important:** This is safe because it's YOUR local server with a self-signed certificate. The warning is normal for development.

---

## 🎮 Test the Game

Once connected:
1. Go to `https://192.168.1.121:8000/game/`
2. Tap "ENABLE CAMERA"
3. Grant camera permissions when prompted
4. Your camera should now work with pose detection!

---

## 🚫 Troubleshooting

### Problem: Can't Connect / Page Won't Load

**Check 1: Same WiFi Network**
```bash
# On computer, check your IP:
ifconfig | grep "inet " | grep -v 127.0.0.1

# Should show: 192.168.1.121
```

**Check 2: Firewall**
Your Mac firewall might be blocking connections. To allow:
1. System Preferences → Security & Privacy → Firewall
2. Click "Firewall Options"
3. Uncheck "Block all incoming connections"
4. Or add Python to allowed apps

**Check 3: Server is Running**
Make sure you see:
```
* Running on https://192.168.1.121:8000
```

### Problem: Certificate Warning Won't Go Away

This is normal! Self-signed certificates always show warnings. Just click "Proceed" or "Advanced" → "Continue".

### Problem: Camera Still Won't Load

1. Make sure you're using HTTPS (https://, not http://)
2. Grant camera permissions when browser asks
3. Try refreshing the page
4. Check browser console for errors (F12 on desktop)

---

## ⚡ Better Solution: Use Ngrok (No Certificate Warnings!)

If you're tired of certificate warnings, use ngrok:

### Install Ngrok
```bash
# macOS
brew install ngrok

# Or download from https://ngrok.com/
```

### Use Ngrok
```bash
# Start ngrok in another terminal (keep Django running)
ngrok http 8000
```

You'll get a public HTTPS URL like:
```
https://abc123.ngrok-free.app
```

**Benefits:**
- ✅ Real SSL certificate (no warnings!)
- ✅ Works from any device, any network
- ✅ Easy to share with others
- ✅ Easier to test

**Drawback:**
- URL changes every time you restart ngrok (unless you have a paid account)

---

## 🔒 Security Note

**Local IP (192.168.1.121):**
- Only accessible on your WiFi network
- Safe for development and testing
- Not accessible from the internet

**Ngrok:**
- Accessible from anywhere on the internet
- Don't share the URL publicly
- Don't use with sensitive data
- Good for testing and demos

---

## 📞 Quick Reference

```bash
# Start server for mobile access
.venv/bin/python manage.py runserver_plus 0.0.0.0:8000 --cert-file cert.pem --key-file key.pem

# Check your IP
ifconfig | grep "inet " | grep -v 127.0.0.1

# Use ngrok (better alternative)
ngrok http 8000
```

### Current Setup
- **Computer IP:** 192.168.1.121
- **Port:** 8000
- **Mobile URL:** https://192.168.1.121:8000/
- **Game URL:** https://192.168.1.121:8000/game/

---

## 💡 Pro Tips

1. **Save to Home Screen** (Mobile)
   - On iOS: Share button → "Add to Home Screen"
   - On Android: Menu → "Add to Home Screen"
   - Launch like a native app!

2. **QR Code**
   - Generate a QR code for `https://192.168.1.121:8000/`
   - Scan from mobile to access quickly
   - Use: https://www.qr-code-generator.com/

3. **Test Camera First**
   - Try accessing device camera with simple test
   - Make sure permissions are granted
   - HTTPS is required for camera access

4. **Keep Computer Awake**
   - Prevent Mac from sleeping while testing
   - System Preferences → Battery → Prevent automatic sleeping

---

## ✅ You're All Set!

Your Django server is now accessible from mobile devices at:

**https://192.168.1.121:8000/**

Open this URL on your phone and test the game! 🎮📱

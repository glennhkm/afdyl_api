# Vercel Deployment Guide

## Prerequisites

1. **Akun Vercel** - Daftar di [vercel.com](https://vercel.com)
2. **Git Repository** - Push code ke GitHub, GitLab, atau Bitbucket
3. **Vercel CLI** (opsional) - `npm install -g vercel`

---

## 🚀 Deployment Steps

### Metode 1: Via Vercel Dashboard (Recommended)

#### Step 1: Prepare Repository

```bash
# Initialize git (jika belum)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Ready for Vercel deployment"

# Create repository di GitHub dan push
git remote add origin YOUR_GITHUB_REPO_URL
git branch -M main
git push -u origin main
```

#### Step 2: Import ke Vercel

1. Buka [vercel.com/new](https://vercel.com/new)
2. Login dengan GitHub/GitLab/Bitbucket
3. Klik **"Import Project"**
4. Pilih repository **Afdyl-API**
5. Vercel akan auto-detect konfigurasi dari `vercel.json`

#### Step 3: Configure Project

**Framework Preset:** Other  
**Root Directory:** `./` (biarkan default)  
**Build Command:** (kosongkan, tidak perlu)  
**Output Directory:** (kosongkan, tidak perlu)  

#### Step 4: Environment Variables (Optional)

Tambahkan environment variables jika diperlukan:
- `SECRET_KEY` = (generate random key)

```bash
# Generate random secret key
python -c "import secrets; print(secrets.token_hex(32))"
```

#### Step 5: Deploy

1. Klik **"Deploy"**
2. Tunggu proses deployment (biasanya 1-3 menit)
3. Setelah selesai, Anda akan mendapat URL: `https://your-project.vercel.app`

---

### Metode 2: Via Vercel CLI

```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy (first time - follow prompts)
vercel

# Deploy to production
vercel --prod
```

---

## ✅ Post-Deployment Testing

### Test Endpoints

```bash
# Replace YOUR_VERCEL_URL with your actual URL

# Health check
curl https://YOUR_VERCEL_URL/api/health

# Root endpoint
curl https://YOUR_VERCEL_URL/api/

# Tashkeel endpoint
curl -X POST https://YOUR_VERCEL_URL/api/tashkeel \
  -H "Content-Type: application/json" \
  -d '{"text": "السلام عليكم"}'
```

---

## 🔧 Troubleshooting

### Issue 1: "Module not found" Error

**Cause:** Dependencies tidak terinstall  
**Solution:** Pastikan semua dependencies ada di `requirements.txt`

```bash
# Verify requirements.txt
cat requirements.txt
```

### Issue 2: Cold Start Timeout

**Cause:** Mishkal library membutuhkan waktu inisialisasi  
**Solution:** Sudah ditangani dengan membuat instance per request

### Issue 3: CORS Errors

**Cause:** CORS configuration  
**Solution:** Update `app/__init__.py` jika perlu restrict origins:

```python
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://your-frontend.com"],
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"]
    }
})
```

### Issue 4: 500 Internal Server Error

**Check Logs:**
1. Go to Vercel Dashboard
2. Select your project
3. Click "Deployments"
4. Click on the latest deployment
5. Check "Functions" logs

---

## 🔄 Continuous Deployment

Vercel automatically deploys:
- **Every push to main branch** → Production
- **Every push to other branches** → Preview deployment
- **Every pull request** → Preview deployment

### Configure Branch Deployments

In Vercel Dashboard → Settings → Git:
- Production Branch: `main`
- Preview Branches: All branches

---

## 🌐 Custom Domain

### Add Custom Domain

1. Go to Project Settings → Domains
2. Add your domain (e.g., `api.yourdomain.com`)
3. Configure DNS:

**For subdomain:**
```
Type: CNAME
Name: api
Value: cname.vercel-dns.com
```

**For apex domain:**
```
Type: A
Name: @
Value: 76.76.19.19
```

4. Wait for DNS propagation (up to 24 hours)

---

## 📊 Monitoring

### View Analytics

1. Go to Vercel Dashboard
2. Select your project
3. Click "Analytics" to see:
   - Request count
   - Response time
   - Error rate
   - Geographic distribution

### Function Logs

View real-time logs:
1. Vercel Dashboard → Your Project
2. Click "Functions"
3. Select `api/index.py`
4. View execution logs

---

## 🔒 Security Best Practices

### 1. Environment Variables

Never commit sensitive data. Use Vercel Environment Variables:

```bash
# Via CLI
vercel env add SECRET_KEY

# Via Dashboard
Settings → Environment Variables → Add
```

### 2. Rate Limiting

Consider adding rate limiting for production:

```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["100 per hour"]
)

@app.route('/api/tashkeel', methods=['POST'])
@limiter.limit("50 per hour")
def add_tashkeel():
    # ... your code
```

### 3. CORS Configuration

Restrict origins in production:

```python
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://yourdomain.com"],
        "methods": ["GET", "POST", "OPTIONS"]
    }
})
```

---

## 📝 Deployment Checklist

Before deploying, ensure:

- [x] All tests passing (`pytest`)
- [x] `requirements.txt` is complete
- [x] `vercel.json` is configured
- [x] `.vercelignore` excludes unnecessary files
- [x] Environment variables are set (if needed)
- [x] CORS is properly configured
- [x] Error handling is comprehensive
- [x] API documentation is up to date
- [x] Git repository is clean (`git status`)

---

## 🎯 Expected Result

After successful deployment:

✅ **API URL:** `https://your-project.vercel.app`  
✅ **Endpoints:**
- `GET /api/` - API info
- `GET /api/health` - Health check
- `POST /api/tashkeel` - Add tashkeel

✅ **Features:**
- Automatic HTTPS
- Global CDN
- Automatic scaling
- Zero-downtime deployments
- Preview deployments for PRs

---

## 📱 Testing Your Deployed API

### Using cURL

```bash
# Set your API URL
export API_URL="https://your-project.vercel.app"

# Test health
curl $API_URL/api/health

# Test tashkeel
curl -X POST $API_URL/api/tashkeel \
  -H "Content-Type: application/json" \
  -d '{"text": "بسم الله الرحمن الرحيم"}'
```

### Using Python

```python
import requests

API_URL = "https://your-project.vercel.app"

# Test API
response = requests.post(
    f"{API_URL}/api/tashkeel",
    json={"text": "السلام عليكم"}
)

print(response.json())
```

---

## 🔄 Update Deployment

```bash
# Make changes to your code
git add .
git commit -m "Update: description of changes"
git push

# Vercel will automatically deploy the changes
```

---

## 📞 Support

- **Vercel Documentation:** https://vercel.com/docs
- **Vercel Community:** https://github.com/vercel/vercel/discussions
- **API Issues:** Create issue on your GitHub repo

---

## 🎉 Success!

Your API is now live and accessible globally! 🌍

**Next Steps:**
1. Share your API URL with users
2. Monitor usage in Vercel Dashboard
3. Set up custom domain (optional)
4. Add authentication for production use (recommended)
5. Implement rate limiting (recommended)

Happy coding! 🚀

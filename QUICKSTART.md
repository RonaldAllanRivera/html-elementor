# Quick Start - HTML to Elementor Converter

## 🚀 Get Converting in 2 Minutes

### Option 1: Local Development (No Docker)

```bash
# 1. Start backend
cd backend
source venv/bin/activate  # or: ./venv/bin/activate
python manage.py runserver

# 2. Test conversion (in another terminal)
cd backend
python test_conversion.py
```

### Option 2: Docker (Recommended)

```bash
# 1. Start services
docker-compose up -d backend

# 2. Run migrations
docker-compose exec backend python manage.py migrate

# 3. Test conversion
curl -X POST http://localhost:8000/api/convert/ \
  -H "Content-Type: application/json" \
  -d '{
    "html_content": "<section class=\"hero\"><h1>Hello World</h1><p>Test conversion</p></section>",
    "filename": "test.html"
  }'
```

---

## 📡 API Endpoints (No Auth Required)

### 1. Convert HTML (Get JSON Response)

```bash
POST http://localhost:8000/api/convert/
```

**Request:**
```json
{
  "html_content": "<html>...</html>",
  "filename": "optional.html"
}
```

**Response:**
```json
{
  "success": true,
  "filename": "optional.json",
  "elementor_json": { ... },
  "stats": {
    "widget_count": 5,
    "section_count": 2
  }
}
```

### 2. Convert & Download (Get JSON File)

```bash
POST http://localhost:8000/api/convert/download/
```

**Request:** Same as above

**Response:** JSON file with `Content-Disposition: attachment`

### 3. Health Check

```bash
GET http://localhost:8000/api/health/
```

---

## 🧪 Test with Real HTML

### Example 1: Hero Section

```bash
curl -X POST http://localhost:8000/api/convert/ \
  -H "Content-Type: application/json" \
  -d '{
    "html_content": "<section class=\"hero\" style=\"background:#1A1D3A\"><h1>Welcome</h1><p>Get started today</p><a href=\"/signup\" class=\"btn\">Sign Up</a></section>"
  }' | jq .
```

### Example 2: Card Grid

```bash
curl -X POST http://localhost:8000/api/convert/ \
  -H "Content-Type: application/json" \
  -d '{
    "html_content": "<div class=\"card-grid\"><div class=\"card\"><h3>Feature 1</h3><p>Description</p></div><div class=\"card\"><h3>Feature 2</h3><p>Description</p></div></div>"
  }' | jq .
```

### Example 3: Download File

```bash
curl -X POST http://localhost:8000/api/convert/download/ \
  -H "Content-Type: application/json" \
  -d '{
    "html_content": "<html><body><h1>Test</h1></body></html>",
    "filename": "my-page.html"
  }' -o output.json
```

---

## 🎨 Supported HTML Patterns

### ✅ Currently Supported

- **Hero Sections** - `<section class="hero">` with h1, p, buttons
- **Card Grids** - `<div class="card-grid">` with card children
- **Tables** - `<table>` with responsive mobile layout
- **Text Sections** - Headings, paragraphs, lists
- **Inline Styles** - Background colors, custom CSS

### 🔜 Coming Soon

- Forms
- Image galleries
- Sliders/carousels
- Video embeds
- Custom widgets

---

## 📥 Import to Elementor

1. Get your JSON from the API
2. In WordPress, go to **Elementor → Templates**
3. Click **Import Templates**
4. Upload the `.json` file
5. Edit and customize in Elementor

---

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
lsof -i :8000

# Try different port
python manage.py runserver 8001
```

### Conversion fails
- Check HTML is valid (no unclosed tags)
- Ensure HTML content is not empty
- Check backend logs for errors

### Docker issues
```bash
# View logs
docker-compose logs backend

# Restart
docker-compose restart backend

# Rebuild
docker-compose up -d --build backend
```

---

## 🔥 Next Steps

### Phase 1 (Current): Core Conversion ✅
- [x] HTML parser
- [x] Elementor builder
- [x] Simple API (no auth)
- [ ] Basic frontend UI
- [ ] Test with real samples

### Phase 2: User Experience
- [ ] Add authentication
- [ ] Save conversion history
- [ ] Async processing (Celery)
- [ ] Better error messages

### Phase 3: SaaS Features
- [ ] User accounts
- [ ] Subscription plans
- [ ] Usage limits
- [ ] Team management

---

## 💡 Pro Tips

1. **Test locally first** - Use `test_conversion.py` before building frontend
2. **Start simple** - Test with basic HTML, then add complexity
3. **Check output** - Import JSON to Elementor to verify quality
4. **Report issues** - If conversion fails, save the HTML for debugging
5. **No auth needed** - Focus on conversion quality first, add auth later

---

## 📚 Documentation

- **Full Plan**: See `PLAN.md`
- **Docker Setup**: See `DOCKER_SETUP.md`
- **Backend Setup**: See `backend/BACKEND_SETUP.md`
- **API Docs**: Coming soon (Swagger/OpenAPI)

---

**Ready to convert?** Run `python backend/test_conversion.py` now! 🚀

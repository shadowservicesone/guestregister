# 🚀 Shadow Guest Generator API

Guest register API for **Garena Free Fire** — powered by **Shadow Gamerz**.

Hosted on **Vercel** ⚡ | Domain: `guest.freefireth.site`

---

## 📌 Endpoint

```
GET /register?api_key=YOUR_KEY&pass=YOUR_PASSWORD
```

### Query Parameters

| Param   | Required | Description                     |
|---------|----------|---------------------------------|
| `api_key` | ✅ Yes | API authentication key          |
| `pass`    | ✅ Yes | Password for the guest account  |

---

## ✅ Example Request

```bash
curl "https://guest.freefireth.site/register?api_key=ShadowGMRFF&pass=TESTPASS123"
```

### Success Response (200 OK)

```json
{
  "uid": 8463036123
}
```

### Error Response (429 / 401 / 400)

```json
{
  "error": "error_too_many_requests"
}
```

```json
{
  "error": "unauthorized"
}
```

```json
{
  "error": "pass required"
}
```

---

## 🏠 Index Page

Open in browser:

```
https://guest.freefireth.site/
```

A professional dark-themed landing page with:
- ✦ Shadow Guest Generator branding
- 🔗 Telegram / Instagram / Channel / YouTube buttons
- 📡 API status indicator

---

## 🔧 Environment Variables

| Variable        | Default            | Description                  |
|-----------------|--------------------|------------------------------|
| `GUEST_API_KEY` | `ShadowGMRFF`      | API key for authentication   |

### Set on Vercel:

```bash
vercel env add GUEST_API_KEY
```

Or via **Vercel Dashboard → Project → Settings → Environment Variables**

---

## 🛠 Local Development

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the server
python app.py

# 3. Test
curl "http://localhost:5000/register?api_key=ShadowGMRFF&pass=TESTPASS123"
```

---

## ☁️ Deploy to Vercel

### Option A: Vercel CLI

```bash
# Install Vercel CLI
npm i -g vercel

# Login
vercel login

# Deploy (from project folder)
vercel

# Deploy to production
vercel --prod
```

### Option B: GitHub Integration

1. Push this repo to GitHub
2. Go to [vercel.com/new](https://vercel.com/new)
3. Import the repository
4. Set environment variable `GUEST_API_KEY`
5. Click **Deploy**

---

## 🌐 Custom Domain

1. Go to **Vercel Dashboard → Project → Settings → Domains**
2. Add `guest.freefireth.site`
3. In your DNS provider, add:

```
Type: CNAME
Name: guest
Value: cname.vercel-dns.com
```

4. Wait for DNS propagation (5–30 min)
5. Vercel auto-issues SSL certificate

---

## 📁 Project Structure

```
.
├── app.py              # Flask app (routes + logic)
├── requirements.txt    # Python dependencies
├── vercel.json         # Vercel config
└── README.md           # This file
```

---

## 🔒 Security Notes

- ✅ Always use **HTTPS** in production (Vercel provides free SSL)
- ✅ Keep `GUEST_API_KEY` secret — use environment variables
- ⚠️ Password travels in URL query (`?pass=...`) — visible in logs. For maximum security, consider moving to POST.

---

## 📞 Contact

- **Telegram**: [@ShadowGMRFF](https://t.me/ShadowGMRFF)
- **Instagram**: [@ShadowGamerzSF](https://instagram.com/ShadowGamerzSF)
- **Channel**: [@ShadowGamerzOfficial](https://t.me/ShadowGamerzOfficial)
- **YouTube**: [@TheShadowGamerFF](https://youtube.com/@TheShadowGamerFF)

---

© 2026 **Shadow Gamerz** — All Rights Reserved

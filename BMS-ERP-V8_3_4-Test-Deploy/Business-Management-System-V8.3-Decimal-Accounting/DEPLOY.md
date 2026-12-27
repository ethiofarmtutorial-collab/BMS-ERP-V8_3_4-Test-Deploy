# BMS V8.3 — በቀላሉ Deploy ማድረግ

ይህ ፕሮጀክት Flask (Python) ነው። ከታች ካሉት መንገዶች አንዱን ይምረጡ።

## አስፈላጊ Environment Variables

| Variable | ትርጉም |
|---|---|
| `SECRET_KEY` | ረጅም ድንገተኛ ሚስጥር (`python make_env.py` ይፈጥራል)። ሁልጊዜ ተመሳሳይ መሆን አለበት |
| `APP_ENV=production` | production ሁነታ |
| `DATABASE_URL` | PostgreSQL URL (ከሌለ SQLite ይጠቀማል) |
| `HTTPS=1`, `TRUST_PROXY=1` | site በ HTTPS ሲሆን |
| `ADMIN_EMAIL`, `ADMIN_PASSWORD` | የመጀመሪያው Super Admin (በራስ ይፈጠራል)። Password ቢያንስ 16 ቁምፊ፣ ትንሽ+ትልቅ ፊደል፣ ቁጥር፣ ምልክት |

Start command (በሁሉም host): `sh start.sh`
Health check: `/healthz`

## 1. Render.com (ቀላሉ)
1. ኮዱን GitHub ላይ ያስቀምጡ።
2. Render → New → **Blueprint** → repo ይምረጡ (`render.yaml` ራሱ ይነበባል)።
3. `ADMIN_EMAIL` እና `ADMIN_PASSWORD` ይሙሉ → Deploy።

## 2. Railway / Heroku / Koyeb (Procfile)
1. Repo ያገናኙ፤ PostgreSQL add ያድርጉ (`DATABASE_URL` በራስ ይገባል)።
2. Variables ያስገቡ: `APP_ENV=production`, `SECRET_KEY`, `HTTPS=1`, `TRUST_PROXY=1`, `PGSSLMODE=require`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`።
3. Deploy።

## 3. VPS በ Docker (HTTPS በራስ)
```bash
python make_env.py          # .env ይፈጥራል
nano .env                   # DOMAIN, ADMIN_EMAIL, ADMIN_PASSWORD ይሙሉ
docker compose -f docker-compose.yml -f docker-compose.https.yml up -d --build
```
Domain A record ወደ server IP መጠቆም አለበት። Caddy ራሱ SSL ያወጣል።

HTTPS ሳይኖር ለሙከራ: `docker compose up -d --build` → `http://SERVER_IP:8000`
(በ http ላይ `HTTPS=0` ይሁን፣ አለበለዚያ login አይሰራም።)

## 4. ማንኛውም Docker host (Fly.io, Cloud Run, ወዘተ)
`Dockerfile` ተካቷል፤ `PORT` ይደግፋል። SQLite ከተጠቀሙ `/data` ላይ persistent volume ያያይዙ፤ ይመረጣል PostgreSQL።

## 5. Shared/cPanel hosting (Python App)
Python 3.10+ ይምረጡ፣ `pip install -r requirements.txt`፣ startup file `app.py` ላይ `app` ይጠቁሙ፣ የ env variables ያስገቡ።

## 6. ኮምፒውተር ላይ (Windows)
`run_windows.bat` ሁለቴ ይጫኑ → http://127.0.0.1:5000

## ከ Deploy በኋላ
- Super Admin password ከ deploy በኋላ `ADMIN_PASSWORD` ከ env ያስወግዱ።
- Database backup ይያዙ (`backup_postgres.sh` / `backup.py`)።
- Redeploy ሲያደርጉ ተመሳሳይ `SECRET_KEY` እና ተመሳሳይ database ይጠቀሙ።

- Password ለመቀየር/ለማስጀመር: host console ላይ `python create_super_admin.py --reset`።
- ሁሉም secrets በ host Environment Variables ውስጥ ብቻ ናቸው፤ በኮድ ውስጥ ምንም password የለም። `.env` ፋይልን በጭራሽ Git ላይ አያስቀምጡ።

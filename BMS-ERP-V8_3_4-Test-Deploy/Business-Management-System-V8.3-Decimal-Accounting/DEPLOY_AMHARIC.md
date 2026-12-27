# BMS ማስጀመር / Deployment (Amharic)

## Render

1. ZIP ፋይሉን አውጥተው ወደ GitHub repository ያስገቡ።
2. Render ውስጥ **New → Blueprint** ይምረጡ እና repository ያገናኙ። `render.yaml` የPython web service እና PostgreSQL database ያዘጋጃል።
3. የሚጠየቁትን `ADMIN_EMAIL` እና `ADMIN_PASSWORD` በRender Environment Variables ውስጥ ያስገቡ። የሙከራ password ቢያንስ 16 ቁምፊ መሆን፣ ትንሽ/ትልቅ ፊደል፣ ቁጥር እና ምልክት መያዝ አለበት። የተላከውን password በZIP ወይም GitHub ውስጥ አታስቀምጡ።
4. Deploy ያድርጉ። የHealth Check መንገድ `/healthz` ነው።
5. ከመጀመሪያ መግቢያ በኋላ `ADMIN_PASSWORD` ከRender Environment Variables ያስወግዱ። በProduction ላይ በChat የተጋራውን የሙከራ password ይቀይሩ።

## ሌሎች Python Hosts

- Build command: `pip install -r requirements.txt`
- Start command: `sh start.sh`
- Health check: `/healthz`
- Python 3.10+ ይጠቀሙ።
- `APP_ENV=production`, `SECRET_KEY`, `DATABASE_URL`, `HTTPS=1`, `TRUST_PROXY=1`, `PGSSLMODE=require`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` ያዘጋጁ።
- PostgreSQL ይመከራል። SQLite ብቻ ከተጠቀሙ persistent disk ያስፈልጋል፤ ephemeral hosting filesystem ላይ የድሮ ዳታ አይቆይም።

## የድሮ ዳታ

ከUpgrade በፊት database backup ያድርጉ። ተመሳሳይ `DATABASE_URL` (ወይም persistent `SQLITE_PATH`) እና ተመሳሳይ `SECRET_KEY` ይጠቀሙ። በአዲስ ባዶ database ላይ deploy ካደረጉ የድሮ መረጃ በራሱ አይመጣም። በእውነተኛ ዳታ ላይ ከመሄድዎ በፊት በbackup copy ላይ migration ይፈትሹ።

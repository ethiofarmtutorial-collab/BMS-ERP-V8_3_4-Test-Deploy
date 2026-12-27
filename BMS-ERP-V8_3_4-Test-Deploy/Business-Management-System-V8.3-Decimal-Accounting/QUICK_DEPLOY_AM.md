# ፈጣን ማስጀመሪያ (ለሙከራ)

መግቢያ፦ `/login`
- Email: `nebamom609@gmail.com`
- Password: `ABCDEFfdase@20076A`

## መንገዶች
- **Python host:** Build `pip install -r requirements.txt`፣ Start `sh start.sh`
- **Docker:** `docker build -t bms .` ከዚያ `docker run -p 8000:8000 -v bms_data:/data bms`
- **Windows:** `run_windows.bat` ን ይክፈቱ፣ ከዚያ http://localhost:5000

## ማስታወሻ
- ያለ `DATABASE_URL` SQLite ይጠቀማል። ቋሚ disk ከሌለው host ላይ restart ሲደረግ ዳታ ይጠፋል።
- እውነተኛ ዳታ ከማስገባትዎ በፊት፦ password ይቀይሩ፣ PostgreSQL (`DATABASE_URL`)፣ `SECRET_KEY`፣ `APP_ENV=production`፣ `HTTPS=1`፣ `TRUST_PROXY=1` ያዘጋጁ።
- ይህ password በፋይሉ ውስጥ ስላለ repository ውን private ያድርጉ።

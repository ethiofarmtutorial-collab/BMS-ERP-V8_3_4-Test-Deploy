@echo off
cd /d "%~dp0"
py -m pip install -r requirements.txt
if not defined ADMIN_EMAIL set "ADMIN_EMAIL=nebamom609@gmail.com"
if not defined ADMIN_PASSWORD set "ADMIN_PASSWORD=ABCDEFfdase@20076A"
py create_super_admin.py
py app.py
pause

@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe py -3.12 -m venv .venv
if not exist .venv\Scripts\python.exe goto gagal
if not exist .venv\siap (
 .venv\Scripts\python.exe -m pip install -r requirements.txt
 if errorlevel 1 goto gagal
 echo OK > .venv\siap
)
.venv\Scripts\python.exe -m streamlit run app.py --server.address localhost
pause
exit /b
:gagal
echo Periksa Python 3.12 64-bit, Python Launcher dan koneksi internet.
pause

@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0.."
set PYTHONDONTWRITEBYTECODE=1
set PYTHONUTF8=1
set PY=python
set PYW=pythonw
where python >nul 2>&1 || set PY=py
where pythonw >nul 2>&1 || set PYW=pyw
set URL=http://localhost:8795

echo [1/3] Chay script va dung lai trang demo...
%PY% demo\them-minh-chung.py >nul || goto :fail

echo [2/3] Bat may chu chay nen tai %URL% ...
%PY% -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8795/',timeout=2)" >nul 2>&1
if errorlevel 1 start "" %PYW% demo\server.py
timeout /t 2 /nobreak >nul 2>&1
%PY% -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8795/',timeout=5)" >nul 2>&1 || goto :fail

echo [3/3] Mo trinh duyet...
if not "%1"=="auto" start "" %URL%
echo.
echo Xong. May chu dang chay nen. Tat bang: demo\tat-localhost.bat
if not "%1"=="auto" timeout /t 5
exit /b 0

:fail
echo [LOI] Khong bat duoc demo.
if not "%1"=="auto" pause
exit /b 1

@echo off
set PY=python
where python >nul 2>&1 || set PY=py
%PY% -c "import urllib.request as u; u.urlopen(u.Request('http://127.0.0.1:8795/tat',data=b'',headers={'X-Demo':'tat'}),timeout=3)" >nul 2>&1
if errorlevel 1 (echo May chu khong chay.) else (echo Da tat may chu demo.)
if not "%1"=="auto" timeout /t 3

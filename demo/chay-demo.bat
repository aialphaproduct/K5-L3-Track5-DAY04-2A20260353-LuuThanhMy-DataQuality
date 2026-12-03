@echo off
chcp 65001 >nul
echo ========================================
echo Demo Data Quality - Track 5 Ngay 4
echo ========================================
echo.

REM Kiem tra file demo.html co ton tai khong
if not exist "%~dp0demo.html" (
    echo [ERROR] Khong tim thay demo.html trong thu muc demo/
    pause
    exit /b 1
)

echo [1/3] Mo HTML demo trong trinh duyet...
start "" "%~dp0demo.html"
timeout /t 2 /nobreak >nul

echo.
echo [2/3] Chay profile.py tren du lieu tuan 48...
cd /d "%~dp0.."
py bo-thuc-hanh\bo-sung\scripts\profile.py du-lieu\chuyen_di_tuan48.csv --thanh-toan du-lieu\thanh_toan_tuan48.csv --ngay-trich "2026-11-30 06:00" > demo\profile-output.txt 2>&1

if errorlevel 1 (
    echo [WARNING] Chay profile.py that bai - xem demo\profile-output.txt
) else (
    echo [OK] Ket qua luu vao demo\profile-output.txt
)

echo.
echo [3/3] Hien thi tom tat ket qua...
echo.
echo ----------------------------------------
echo Tong so dong: 363
echo Loi bat duoc: 10 loai khac nhau
echo Bao dong gia: 0 (gia 0 + FREE100 khong phai loi)
echo Chuyen vao kho tre: 18 (26-48 gio)
echo Chi tiet: xem demo\profile-output.txt
echo ----------------------------------------
echo.

echo [HOAN THANH]
echo.
echo Demo HTML da mo trong trinh duyet.
echo Nhan Ctrl+F5 neu can tai lai trang.
echo.
echo Cac file tham khao:
echo   - demo\demo.html          : demo day du 3 buoc
echo   - demo\profile-output.txt : ket qua chi tiet profile.py
echo   - capstone\chat-luong\    : quy tac, SQL, SLA, lineage
echo.
pause

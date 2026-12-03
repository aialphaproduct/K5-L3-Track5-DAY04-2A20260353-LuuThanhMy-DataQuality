@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0.."
set PYTHONDONTWRITEBYTECODE=1
set PYTHONUTF8=1
set PY=python
where python >nul 2>&1 || set PY=py
set AUTO=%1

echo ==========================================================
echo   LUONG DU LIEU CASECO - TUAN 48
echo.
echo   chuyen_di.csv   --^> stg_chuyen_di  --\
echo                                          --^> doanh_thu_theo_kenh --^> Dashboard
echo   thanh_toan.csv  --^> stg_thanh_toan --/
echo   chuyen_di.csv   --^> dac_trung_tai_xe
echo ==========================================================
call :wait

echo.
echo [BUOC 1/4] Chay pipeline goc (TRUOC KHI SUA)
echo ----------------------------------------------------------
%PY% scripts\chay_pipeline.py || goto :fail
call :wait

echo.
echo [BUOC 2/4] Chay quy tac chat luong (so dong vi pham)
echo ----------------------------------------------------------
%PY% -m labkit --chay-luat || goto :fail
call :wait

echo.
echo [BUOC 3/4] Chay thu lenh sua tung buoc (khong sua du-lieu\)
echo   Cot so: tong doanh thu theo kenh, doi_tac 23/11, doi_tac 24/11, so nhan kenh
echo ----------------------------------------------------------
%PY% demo\them-minh-chung.py || goto :fail
call :wait

echo.
echo [BUOC 4/4] Mo dashboard: demo\demo.html
echo ----------------------------------------------------------
if not "%AUTO%"=="auto" start "" "%~dp0demo.html"
echo [HOAN THANH]
call :wait
exit /b 0

:wait
if not "%AUTO%"=="auto" (
    echo.
    echo Nhan phim bat ky de tiep tuc...
    pause >nul
)
exit /b 0

:fail
echo.
echo [LOI] Buoc vua roi chay that bai.
call :wait
exit /b 1

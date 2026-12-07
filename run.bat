@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"

echo ==========================================
echo   Nen anh bang Truncated SVD
echo ==========================================

if exist ".venv\Scripts\python.exe" goto :check_deps

echo [1/3] Dang kiem tra Python tren may...
py -3 -c "import sys" >nul 2>&1
if not errorlevel 1 (
    set "PY_CMD=py -3"
    goto :create_venv
)

python -c "import sys" >nul 2>&1
if not errorlevel 1 (
    set "PY_CMD=python"
    goto :create_venv
)

echo.
echo [LOI] May ban chua cai Python hoac chua them Python vao PATH.
echo Vui long tai Python tai: https://www.python.org/downloads/
echo (Nho tich chon "Add python.exe to PATH" khi cai dat.)
echo.
pause
exit /b 1

:create_venv
echo [2/3] Dang tao moi truong ao (.venv)...
%PY_CMD% -m venv .venv
if errorlevel 1 (
    echo [LOI] Khong tao duoc moi truong ao .venv.
    pause
    exit /b 1
)

:check_deps
".venv\Scripts\python.exe" -c "import numpy, matplotlib, PIL" >nul 2>&1
if errorlevel 1 (
    echo [3/3] Dang cai dat thu vien tu requirements.txt...
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 (
        echo [LOI] Cai dat thu vien that bai. Kiem tra ket noi mang va thu lai.
        pause
        exit /b 1
    )
)

echo.
echo Dang chay chuong trinh...
if "%~1"=="" (
    ".venv\Scripts\python.exe" svd_compress.py
) else (
    ".venv\Scripts\python.exe" svd_compress.py "%~1"
)

echo.
pause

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

echo Khong tim thay Python he thong - dang tu dong thiet lap Python 3.12...
if not exist ".tools" mkdir ".tools"
if not exist ".tools\uv.exe" (
    where uv >nul 2>&1
    if not errorlevel 1 (
        set "UV_CMD=uv"
        goto :uv_setup
    )
    echo Dang tai cong cu uv...
    curl.exe -L -f -o ".tools\uv.zip" "https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip"
    if errorlevel 1 (
        echo [LOI] Khong tai duoc cong cu cai dat Python. Vui long kiem tra mang hoac cai Python tai: https://www.python.org/downloads/
        pause
        exit /b 1
    )
    tar.exe -xf ".tools\uv.zip" -C ".tools"
    del /q ".tools\uv.zip" >nul 2>&1
)
set "UV_CMD=.tools\uv.exe"

:uv_setup
echo [2/3] Dang tai Python 3.12 va tao moi truong ao (.venv)...
"%UV_CMD%" venv .venv --python 3.12 --seed
if errorlevel 1 (
    echo [LOI] Khong tao duoc moi truong ao .venv.
    pause
    exit /b 1
)
echo [3/3] Dang cai dat thu vien tu requirements.txt...
"%UV_CMD%" pip install --python ".venv\Scripts\python.exe" -r requirements.txt
if errorlevel 1 (
    echo [LOI] Cai dat thu vien that bai. Kiem tra ket noi mang va thu lai.
    pause
    exit /b 1
)
goto :run_app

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

:run_app
echo.
echo Dang chay chuong trinh...
if "%~1"=="" (
    ".venv\Scripts\python.exe" svd_compress.py
) else (
    ".venv\Scripts\python.exe" svd_compress.py "%~1"
)

echo.
pause

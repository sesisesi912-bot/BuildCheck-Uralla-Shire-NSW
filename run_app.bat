@echo off
setlocal
cd /d "%~dp0"
echo ==========================================
echo       BUILDCHECK - URALLA SHIRE NSW
echo ==========================================
where py >nul 2>nul
if %errorlevel%==0 (set PYTHON=py) else (set PYTHON=python)
%PYTHON% -c "import flask, geopandas, pandas, openpyxl" >nul 2>nul
if errorlevel 1 (
  echo Installing required packages into the selected Python environment...
  %PYTHON% -m pip install -r requirements.txt
  if errorlevel 1 (echo Dependency installation failed. See message above.& pause& exit /b 1)
)
start "BuildCheck Browser" http://127.0.0.1:5000/
%PYTHON% app.py
pause

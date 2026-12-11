@echo off
setlocal EnableExtensions
cd /d "%~dp0"
set "PYTHON="

where py >nul 2>nul
if not errorlevel 1 (
    py -3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
    if not errorlevel 1 set "PYTHON=py -3"
)

if not defined PYTHON (
    where python >nul 2>nul
    if not errorlevel 1 (
        python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
        if not errorlevel 1 set "PYTHON=python"
    )
)

if not defined PYTHON (
    echo [resume] ERROR: Python 3.10+ was not found. Install Python or the Python Launcher.
    exit /b 1
)

echo [resume] Using %PYTHON%; checking Python >= 3.10...
%PYTHON% -c "import sys; print('[resume] Python', sys.version.split()[0])"
echo [resume] Running generator tests...
%PYTHON% -m unittest discover -s tests -v
if errorlevel 1 exit /b %errorlevel%
echo [resume] Building DOCX...
%PYTHON% generate_resume.py %*
if errorlevel 1 exit /b %errorlevel%
echo [resume] Done.

@echo off
setlocal
cd /d "%~dp0"
echo [resume] Running generator tests...
py -3 -m unittest discover -s tests -v
if errorlevel 1 exit /b %errorlevel%
echo [resume] Building DOCX...
py -3 generate_resume.py %*
if errorlevel 1 exit /b %errorlevel%
echo [resume] Done.

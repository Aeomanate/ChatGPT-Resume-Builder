@echo off
setlocal
cd /d "%~dp0"
echo [resume] Generating DOCX...
py -3 generate_resume.py %*
if errorlevel 1 exit /b %errorlevel%
echo [resume] Done.

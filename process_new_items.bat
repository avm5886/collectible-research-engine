@echo off
setlocal

cd /d "%~dp0"

echo Starting Collectible Research Engine...
echo.

where py >nul 2>nul
if %ERRORLEVEL%==0 (
    py -3 -m app.process_items
) else (
    python -m app.process_items
)

set EXIT_CODE=%ERRORLEVEL%
echo.

if %EXIT_CODE%==0 (
    echo Processing complete.
) else (
    echo Processing failed with exit code %EXIT_CODE%.
)

echo.
pause
exit /b %EXIT_CODE%

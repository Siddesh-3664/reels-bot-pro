@echo off
REM ========================================
REM Reels Bot Pro - Scheduler Installer
REM Auto-detects Python and creates Windows Task
REM ========================================

echo.
echo ========================================
echo  Reels Bot Pro - Scheduler Setup
echo ========================================
echo.

REM Auto-detect Python path
echo [1/4] Detecting Python installation...
set PYTHON_PATH=

REM Try 'python' command first
where python >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    for /f "delims=" %%i in ('where python') do set PYTHON_PATH=%%i
    goto :found_python
)

REM Try 'py' launcher
where py >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    for /f "delims=" %%i in ('where py') do set PYTHON_PATH=%%i
    goto :found_python
)

REM Try common installation paths
if exist "C:\Python312\python.exe" set PYTHON_PATH=C:\Python312\python.exe & goto :found_python
if exist "C:\Python311\python.exe" set PYTHON_PATH=C:\Python311\python.exe & goto :found_python
if exist "C:\Python310\python.exe" set PYTHON_PATH=C:\Python310\python.exe & goto :found_python
if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" set PYTHON_PATH=%LOCALAPPDATA%\Programs\Python\Python312\python.exe & goto :found_python
if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" set PYTHON_PATH=%LOCALAPPDATA%\Programs\Python\Python311\python.exe & goto :found_python
if exist "%LOCALAPPDATA%\Programs\Python\Python310\python.exe" set PYTHON_PATH=%LOCALAPPDATA%\Programs\Python\Python310\python.exe & goto :found_python

REM Python not found
echo [ERROR] Python not found!
echo.
echo Please install Python from https://www.python.org/downloads/
echo Or manually set PYTHON_PATH in this batch file.
echo.
pause
exit /b 1

:found_python
echo [OK] Python found: %PYTHON_PATH%
echo.

REM Get script path
echo [2/4] Locating run.py script...
set SCRIPT_PATH=%~dp0run.py

if not exist "%SCRIPT_PATH%" (
    echo [ERROR] run.py not found at: %SCRIPT_PATH%
    echo.
    pause
    exit /b 1
)

echo [OK] Script found: %SCRIPT_PATH%
echo.

REM Check for admin privileges
echo [3/4] Checking administrator privileges...
net session >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] This script requires Administrator privileges!
    echo Please right-click and select "Run as Administrator"
    echo.
    pause
    exit /b 1
)

echo [OK] Running with administrator privileges
echo.

REM Create scheduled task
echo [4/4] Creating scheduled task...
echo.
echo Task Name: ReelsBotHourly
echo Schedule: Every hour
echo Command: "%PYTHON_PATH%" "%SCRIPT_PATH%"
echo.

REM Delete existing task if present (suppress error if not found)
schtasks /Delete /TN "ReelsBotHourly" /F >nul 2>&1

REM Create new task (silent mode)
schtasks /Create /SC HOURLY /MO 1 /TN "ReelsBotHourly" /TR "\"%PYTHON_PATH%\" \"%SCRIPT_PATH%\"" /F /RL HIGHEST >nul 2>&1

if %ERRORLEVEL% EQU 0 (
    echo [OK] Scheduled task created successfully!
    echo.
    echo ========================================
    echo  Setup Complete!
    echo ========================================
    echo.
    echo Your Reels Bot will now run automatically every hour.
    echo.
    echo To manage the task:
    echo - View: Task Scheduler ^(taskschd.msc^)
    echo - Disable: schtasks /Change /TN "ReelsBotHourly" /DISABLE
    echo - Enable: schtasks /Change /TN "ReelsBotHourly" /ENABLE
    echo - Delete: schtasks /Delete /TN "ReelsBotHourly" /F
    echo.
    echo To run manually now: python "%SCRIPT_PATH%"
    echo.
) else (
    echo [ERROR] Failed to create scheduled task!
    echo.
    echo Please try running this script as Administrator.
    echo.
)

pause

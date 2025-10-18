@echo off
echo mGBA HTTP API Test Runner
echo ========================
echo.

:menu
echo Select an option:
echo 1. Quick Test (fast validation)
echo 2. Manual Test (interactive)
echo 3. Setup Test (troubleshooting)
echo 4. Full Test Suite (pytest)
echo 5. Install Dependencies
echo 6. Exit
echo.
set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" (
    echo Running quick test...
    python quick_test.py
    goto end
)

if "%choice%"=="2" (
    echo Starting manual test...
    python manual_test.py
    goto end
)

if "%choice%"=="3" (
    echo Running setup test...
    python setup_test.py
    goto end
)

if "%choice%"=="4" (
    echo Running full test suite...
    python -m pytest tests/ -v --html=report.html --self-contained-html
    echo Test report saved to report.html
    goto end
)

if "%choice%"=="5" (
    echo Installing dependencies...
    pip install -r requirements.txt
    goto end
)

if "%choice%"=="6" (
    echo Goodbye!
    exit /b 0
)

echo Invalid choice. Please try again.
echo.
goto menu

:end
echo.
echo Press any key to return to menu...
pause >nul
goto menu

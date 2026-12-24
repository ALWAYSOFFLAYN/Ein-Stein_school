@echo off
setlocal
pushd "%~dp0" || exit /b 1
where py >nul 2>nul
if errorlevel 1 goto python
py -3 -c "import sys; sys.exit(sys.version_info < (3,8))" >nul 2>nul
if errorlevel 1 goto python
py -3 start.py
goto done
:python
python -c "import sys; sys.exit(sys.version_info < (3,8))" >nul 2>nul
if errorlevel 1 goto standalone
python start.py
goto done
:standalone
echo Python 3 unavailable. Opening the standalone app.
start "" "CyberSignal.html"
goto exit
:done
if errorlevel 1 pause
:exit
popd
endlocal

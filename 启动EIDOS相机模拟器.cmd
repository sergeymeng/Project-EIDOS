@echo off
setlocal
set "eidos_entry=%~dp0engineering\06-controls\desktop-simulator\simulator.py"
set "eidos_python=%USERPROFILE%\Documents\ResearchTools\Python\research-env\Scripts\pythonw.exe"
if exist "%eidos_python%" (
    start "" "%eidos_python%" -B "%eidos_entry%"
    exit /b
)
python -c "import tkinter, PIL, numpy" >nul 2>&1
if errorlevel 1 (
    echo EIDOS needs desktop Python with Tk, Pillow and NumPy.
    echo Install dependencies with: python -m pip install pillow numpy
    pause
    exit /b 1
)
start "" pythonw -B "%eidos_entry%"

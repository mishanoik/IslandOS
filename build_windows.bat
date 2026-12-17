@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
echo =====================================
echo          IslandOS - сборка EXE
echo =====================================
where py >nul 2>nul
if errorlevel 1 (
  echo ОШИБКА: Python Launcher не найден.
  echo Установи Python 3.11 или новее с python.org и включи Add Python to PATH.
  pause
  exit /b 1
)
py -m pip install --upgrade pip
if errorlevel 1 goto failed
py -m pip install pyinstaller
if errorlevel 1 goto failed
py -m PyInstaller --noconfirm --clean --onefile --windowed --name IslandOS IslandOS.pyw
if errorlevel 1 goto failed
echo.
echo ГОТОВО: dist\IslandOS.exe
pause
exit /b 0
:failed
echo.
echo СБОРКА НЕ УДАЛАСЬ. Скопируй текст ошибки и отправь его мне.
pause
exit /b 1

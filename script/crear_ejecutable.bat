@echo off
echo Instalando PyInstaller...
python -m pip install pyinstaller

echo.
echo Creando ejecutable...
pyinstaller --onefile --noconsole --name "BingSearchBot" bing_search_automation.py

echo.
echo Listo! El ejecutable esta en la carpeta "dist"
pause

@echo off
chcp 65001 >nul
echo ========================================
echo  Gerando ExtratorMP3.exe (GUI Dark)
echo ========================================
echo.

python -m pip install --upgrade pip
python -m pip install yt-dlp customtkinter tkinterdnd2 pyinstaller

echo.
echo Gerando o executavel...
echo.

pyinstaller --noconfirm --onefile --windowed --name "ExtratorMP3" ^
    --hidden-import yt_dlp ^
    --hidden-import customtkinter ^
    --hidden-import tkinterdnd2 ^
    --collect-all yt_dlp ^
    --collect-all customtkinter ^
    --collect-all tkinterdnd2 ^
    extrair_mp3_gui.py

if exist "dist\ExtratorMP3.exe" (
    echo.
    echo ========================================
    echo  SUCESSO! dist\ExtratorMP3.exe
    echo ========================================
) else (
    echo ERRO ao gerar o .exe
)

pause

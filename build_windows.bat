@echo off
chcp 65001 >nul
echo ========================================
echo  Gerando extrair_mp3.exe para Windows
echo ========================================
echo.

python -m pip install --upgrade pip
python -m pip install yt-dlp pyinstaller

echo.
echo Gerando o executavel (pode demorar um pouco)...
echo.

pyinstaller --noconfirm --onefile --console --name "extrair_mp3" ^
    --hidden-import yt_dlp ^
    --collect-all yt_dlp ^
    extrair_mp3.py

if exist "dist\extrair_mp3.exe" (
    echo.
    echo ========================================
    echo  SUCESSO!
    echo  Arquivo gerado: dist\extrair_mp3.exe
    echo ========================================
    echo.
    echo IMPORTANTE: Voce ainda precisa do FFmpeg instalado no Windows.
    echo Veja o README.md para instrucoes.
) else (
    echo.
    echo ERRO: Nao foi possivel gerar o .exe
)

pause

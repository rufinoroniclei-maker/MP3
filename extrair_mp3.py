#!/usr/bin/env python3
"""
Extrator simples de MP3 320kbps a partir de URL de página web.
Usa yt-dlp + FFmpeg.
Funciona no Windows 11 (também Linux e macOS).
"""

import sys
import os
import shutil

def verificar_ffmpeg() -> bool:
    """Verifica se o FFmpeg está disponível no PATH."""
    return shutil.which("ffmpeg") is not None


def extrair_mp3(url: str, pasta_saida: str = ".") -> None:
    """Baixa o áudio da URL e converte para MP3 320kbps."""
    try:
        import yt_dlp
    except ImportError:
        print("Erro: yt-dlp não está instalado.")
        print("Instale com: pip install yt-dlp")
        input("\nPressione Enter para sair...")
        sys.exit(1)

    if not verificar_ffmpeg():
        print("ERRO: FFmpeg não encontrado!")
        print()
        print("O FFmpeg é necessário para converter o áudio para MP3 320kbps.")
        print()
        print("Como instalar no Windows 11:")
        print("  1. Baixe em: https://www.gyan.dev/ffmpeg/builds/")
        print("     (escolha ffmpeg-release-essentials.zip)")
        print("  2. Extraia a pasta e adicione a pasta 'bin' ao PATH do Windows")
        print("  3. Ou coloque o ffmpeg.exe na mesma pasta deste programa")
        print()
        print("Alternativa rápida (PowerShell como Administrador):")
        print('  winget install "FFmpeg (Essentials Build)"')
        print()
        input("Pressione Enter para sair...")
        sys.exit(1)

    # Opções do yt-dlp para forçar MP3 320kbps
    ydl_opts = {
        "format": "bestaudio/best",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "320",
        }],
        "outtmpl": os.path.join(pasta_saida, "%(title)s.%(ext)s"),
        "quiet": False,
        "no_warnings": False,
        "noplaylist": True,
        # Evita caracteres inválidos no nome do arquivo no Windows
        "restrictfilenames": False,
        "windowsfilenames": True,
    }

    print("=" * 55)
    print("  Extrator de MP3 320 kbps")
    print("=" * 55)
    print(f"URL: {url}")
    print("Qualidade: MP3 320 kbps")
    print("-" * 55)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            titulo = info.get("title", "audio")
            print("-" * 55)
            print(f"Concluído!")
            print(f"Arquivo salvo: {titulo}.mp3")
            print("=" * 55)
    except Exception as e:
        print(f"\nErro ao processar a URL:\n{e}")
        input("\nPressione Enter para sair...")
        sys.exit(1)


def main():
    print()
    if len(sys.argv) > 1:
        url = sys.argv[1].strip()
    else:
        url = input("Cole a URL da página (YouTube, SoundCloud, etc.):\n> ").strip()

    if not url:
        print("Nenhuma URL fornecida.")
        input("\nPressione Enter para sair...")
        sys.exit(1)

    if not url.startswith(("http://", "https://")):
        print("URL inválida. Deve começar com http:// ou https://")
        input("\nPressione Enter para sair...")
        sys.exit(1)

    # Salva o MP3 na mesma pasta do executável / script
    if getattr(sys, "frozen", False):
        # Rodando como .exe (PyInstaller)
        pasta_saida = os.path.dirname(sys.executable)
    else:
        pasta_saida = os.path.dirname(os.path.abspath(__file__)) or "."

    extrair_mp3(url, pasta_saida)

    input("\nPressione Enter para sair...")


if __name__ == "__main__":
    main()

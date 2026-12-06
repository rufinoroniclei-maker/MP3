#!/usr/bin/env python3
"""
Extrator simples de MP3 320kbps a partir de URL de página web.
Usa yt-dlp + FFmpeg.
"""

import sys
import os

def extrair_mp3(url: str, pasta_saida: str = ".") -> None:
    """Baixa o áudio da URL e converte para MP3 320kbps."""
    try:
        import yt_dlp
    except ImportError:
        print("Erro: yt-dlp não está instalado.")
        print("Instale com: pip install yt-dlp")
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
        "noplaylist": True,  # Baixa apenas o vídeo/item único, não playlists
    }

    print(f"Baixando e convertendo: {url}")
    print("Qualidade: MP3 320 kbps")
    print("-" * 50)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            titulo = info.get("title", "audio")
            print("-" * 50)
            print(f"Concluído! Arquivo salvo como: {titulo}.mp3")
    except Exception as e:
        print(f"Erro ao processar a URL: {e}")
        sys.exit(1)


def main():
    if len(sys.argv) > 1:
        url = sys.argv[1].strip()
    else:
        url = input("Cole a URL da página (YouTube, etc.): ").strip()

    if not url:
        print("Nenhuma URL fornecida.")
        sys.exit(1)

    if not url.startswith(("http://", "https://")):
        print("URL inválida. Deve começar com http:// ou https://")
        sys.exit(1)

    extrair_mp3(url)


if __name__ == "__main__":
    main()

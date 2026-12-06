# Extrator de MP3 320kbps

Programa simples em Python para extrair áudio de páginas da web (YouTube, Vimeo, etc.) e converter para MP3 na qualidade de 320 kbps.

## Requisitos

- Python 3.8+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- FFmpeg (necessário para a conversão para MP3)

### Instalação rápida

```bash
# Instalar yt-dlp
pip install yt-dlp

# Instalar FFmpeg (Ubuntu/Debian)
sudo apt update && sudo apt install ffmpeg

# No Windows: baixe de https://ffmpeg.org/download.html e adicione ao PATH
# No macOS: brew install ffmpeg
```

## Como usar

```bash
python extrair_mp3.py "https://www.youtube.com/watch?v=EXEMPLO"
```

Ou execute sem argumentos e cole a URL quando solicitado:

```bash
python extrair_mp3.py
```

O arquivo MP3 será salvo na pasta atual com o título do vídeo.

## Opções

- Qualidade fixa em **320 kbps**
- Suporta centenas de sites (YouTube, SoundCloud, Vimeo, etc.)
- Nome do arquivo baseado no título do vídeo

## Licença

Uso livre. Respeite os direitos autorais das músicas/vídeos.

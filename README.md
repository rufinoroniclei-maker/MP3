# Extrator de MP3 320kbps

Programa simples para extrair áudio de páginas da web (YouTube, SoundCloud, Vimeo, etc.) e converter para **MP3 320 kbps**.

Funciona no **Windows 11**, Linux e macOS.

---

## Opção 1 — Baixar o .exe pronto (Windows 11)

1. Vá em **Actions** → clique no último workflow **Build Windows EXE** → **Artifacts**
2. Baixe o arquivo `extrair_mp3-windows`
3. Extraia o `extrair_mp3.exe`

**Importante:** o FFmpeg ainda é necessário (veja abaixo).

---

## Opção 2 — Gerar o .exe no seu PC

1. Instale o [Python 3.12+](https://www.python.org/downloads/) (marque a opção **Add Python to PATH**)
2. Baixe este repositório
3. Dê dois cliques em `build_windows.bat`
4. O arquivo `extrair_mp3.exe` será criado na pasta `dist\`

---

## Opção 3 — Rodar com Python (qualquer sistema)

```bash
pip install yt-dlp
python extrair_mp3.py "https://www.youtube.com/watch?v=EXEMPLO"
```

---

## Instalar o FFmpeg no Windows 11 (obrigatório)

O programa precisa do FFmpeg para gerar o MP3.

### Forma mais fácil (recomendado):

Abra o **PowerShell** ou **Terminal** e digite:

```powershell
winget install "FFmpeg (Essentials Build)"
```

Depois feche e abra o terminal novamente.

### Forma manual:

1. Baixe: https://www.gyan.dev/ffmpeg/builds/ → `ffmpeg-release-essentials.zip`
2. Extraia em `C:\ffmpeg`
3. Adicione `C:\ffmpeg\bin` ao PATH do Windows:
   - Pesquisar “variáveis de ambiente” → Variáveis de Ambiente
   - Em “Variáveis do sistema” selecione `Path` → Editar → Novo
   - Cole: `C:\ffmpeg\bin`
   - OK em tudo e reinicie o terminal

---

## Como usar o programa

1. Coloque o `extrair_mp3.exe` em qualquer pasta
2. Dê dois cliques nele **ou** arraste uma URL / use pelo terminal:

```cmd
extrair_mp3.exe "https://www.youtube.com/watch?v=EXEMPLO"
```

3. O arquivo `.mp3` será salvo na **mesma pasta** do executável

---

## Observações

- Qualidade fixa em **320 kbps**
- Suporta centenas de sites (YouTube, SoundCloud, Vimeo, TikTok, etc.)
- Respeite os direitos autorais dos conteúdos

---

## Estrutura do repositório

| Arquivo | Descrição |
|---------|-----------|
| `extrair_mp3.py` | Código fonte |
| `build_windows.bat` | Gera o .exe no seu PC |
| `.github/workflows/build-windows.yml` | Gera o .exe automaticamente no GitHub |
| `requirements.txt` | Dependências Python |

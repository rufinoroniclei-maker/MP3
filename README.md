# Extrator MP3 320kbps — Interface Gráfica

Programa com interface **dark mode** para extrair áudio de YouTube e outros sites em **MP3 320 kbps**.

- Arraste a URL para a janela ou cole no campo
- Pasta de destino fixa: `E:\Musga\Musicas do youtube`
- Windows 11

---

## Baixar o .exe

1. Vá em **Actions** → **Build Windows EXE** → último run
2. Em **Artifacts** baixe `ExtratorMP3-windows`
3. Extraia o `ExtratorMP3.exe`

---

## FFmpeg (obrigatório)

```powershell
winget install "FFmpeg (Essentials Build)"
```

---

## Uso

1. Abra o `ExtratorMP3.exe`
2. Arraste a URL do vídeo para a área cinza **ou** cole no campo
3. Clique em **Extrair MP3**
4. O arquivo será salvo em `E:\Musga\Musicas do youtube`

---

## Gerar no seu PC

Execute `build_windows.bat` (precisa de Python instalado).

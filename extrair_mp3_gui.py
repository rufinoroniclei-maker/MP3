#!/usr/bin/env python3
"""
Extrator de MP3 320kbps - Interface Gráfica Dark Mode
Windows 11 | Arrastar URL | Pasta fixa: E:\\Musga\\Musicas do youtube
"""

import sys
import os
import shutil
import threading
import customtkinter as ctk
from tkinter import messagebox

# Tentativa de suporte a drag-and-drop (opcional)
try:
    from tkinterdnd2 import DND_TEXT, DND_FILES, TkinterDnD
    HAS_DND = True
except ImportError:
    HAS_DND = False

# ============================================================
# Configurações
# ============================================================
PASTA_DESTINO = r"E:\Musga\Musicas do youtube"
QUALIDADE_MP3 = "320"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


def verificar_ffmpeg() -> bool:
    return shutil.which("ffmpeg") is not None


def garantir_pasta_destino():
    os.makedirs(PASTA_DESTINO, exist_ok=True)


def limpar_url(texto: str) -> str:
    """Extrai URL limpa de texto colado ou arrastado."""
    texto = texto.strip().strip('"').strip("'")
    # Se vier de arquivo .url ou texto com várias linhas
    for linha in texto.splitlines():
        linha = linha.strip()
        if linha.startswith("http://") or linha.startswith("https://"):
            return linha
        if linha.lower().startswith("url="):
            return linha[4:].strip()
    if texto.startswith("http://") or texto.startswith("https://"):
        return texto
    return texto


class App(ctk.CTk if not HAS_DND else TkinterDnD.Tk):
    def __init__(self):
        super().__init__()

        self.title("Extrator MP3 320kbps")
        self.geometry("520x420")
        self.minsize(480, 380)
        self.configure(fg_color="#0d0d0d")

        # Tenta efeito de transparência / acrylic no Windows
        try:
            self.attributes("-alpha", 0.97)
        except Exception:
            pass

        self.baixando = False
        self._construir_ui()

        if HAS_DND:
            self._ativar_drag_drop()

    def _construir_ui(self):
        # Frame principal com bordas suaves
        self.main = ctk.CTkFrame(
            self,
            fg_color="#141414",
            corner_radius=16,
            border_width=1,
            border_color="#2a2a2a",
        )
        self.main.pack(fill="both", expand=True, padx=14, pady=14)

        # Título
        titulo = ctk.CTkLabel(
            self.main,
            text="Extrator MP3",
            font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
            text_color="#e8e8e8",
        )
        titulo.pack(pady=(22, 2))

        sub = ctk.CTkLabel(
            self.main,
            text="320 kbps  ·  YouTube e outros sites",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#6a6a6a",
        )
        sub.pack(pady=(0, 18))

        # Zona de drop / campo de URL
        self.drop_frame = ctk.CTkFrame(
            self.main,
            fg_color="#1a1a1a",
            corner_radius=12,
            border_width=2,
            border_color="#333333",
            height=110,
        )
        self.drop_frame.pack(fill="x", padx=24, pady=(0, 8))
        self.drop_frame.pack_propagate(False)

        self.lbl_drop = ctk.CTkLabel(
            self.drop_frame,
            text="Arraste a URL aqui\nou cole abaixo",
            font=ctk.CTkFont(family="Segoe UI", size=14),
            text_color="#555555",
        )
        self.lbl_drop.pack(expand=True)

        # Entry da URL
        self.entry_url = ctk.CTkEntry(
            self.main,
            placeholder_text="https://www.youtube.com/watch?v=...",
            height=42,
            font=ctk.CTkFont(family="Segoe UI", size=13),
            fg_color="#1a1a1a",
            border_color="#333333",
            border_width=1,
            corner_radius=10,
            text_color="#dddddd",
            placeholder_text_color="#555555",
        )
        self.entry_url.pack(fill="x", padx=24, pady=(4, 14))
        self.entry_url.bind("<Return>", lambda e: self.iniciar_download())

        # Pasta de destino (somente leitura)
        dest_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        dest_frame.pack(fill="x", padx=24, pady=(0, 16))

        ctk.CTkLabel(
            dest_frame,
            text="Salvar em:",
            font=ctk.CTkFont(family="Segoe UI", size=11),
            text_color="#666666",
        ).pack(anchor="w")

        ctk.CTkLabel(
            dest_frame,
            text=PASTA_DESTINO,
            font=ctk.CTkFont(family="Consolas", size=11),
            text_color="#4a9eff",
        ).pack(anchor="w", pady=(2, 0))

        # Botão principal
        self.btn = ctk.CTkButton(
            self.main,
            text="Extrair MP3",
            height=46,
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            fg_color="#1f6aa5",
            hover_color="#2a7fc4",
            corner_radius=10,
            command=self.iniciar_download,
        )
        self.btn.pack(fill="x", padx=24, pady=(0, 14))

        # Status
        self.lbl_status = ctk.CTkLabel(
            self.main,
            text="Pronto",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#666666",
        )
        self.lbl_status.pack(pady=(0, 8))

        # Barra de progresso indeterminada
        self.progress = ctk.CTkProgressBar(
            self.main,
            height=6,
            corner_radius=3,
            fg_color="#222222",
            progress_color="#1f6aa5",
        )
        self.progress.pack(fill="x", padx=24, pady=(0, 18))
        self.progress.set(0)

    def _ativar_drag_drop(self):
        """Ativa arrastar e soltar URL na janela e no frame."""
        try:
            self.drop_target_register(DND_TEXT)
            self.dnd_bind("<<Drop>>", self._on_drop)

            self.drop_frame.drop_target_register(DND_TEXT)
            self.drop_frame.dnd_bind("<<Drop>>", self._on_drop)

            self.entry_url.drop_target_register(DND_TEXT)
            self.entry_url.dnd_bind("<<Drop>>", self._on_drop)
        except Exception:
            pass

    def _on_drop(self, event):
        data = event.data
        if isinstance(data, str):
            url = limpar_url(data)
            self.entry_url.delete(0, "end")
            self.entry_url.insert(0, url)
            self.lbl_drop.configure(text="URL recebida ✓", text_color="#3dd68c")
            self.drop_frame.configure(border_color="#2a6a4a")

    def set_status(self, texto: str, cor: str = "#666666"):
        self.lbl_status.configure(text=texto, text_color=cor)

    def iniciar_download(self):
        if self.baixando:
            return

        url = limpar_url(self.entry_url.get())
        if not url or not url.startswith(("http://", "https://")):
            messagebox.showwarning("URL inválida", "Cole ou arraste uma URL válida.")
            return

        if not verificar_ffmpeg():
            messagebox.showerror(
                "FFmpeg não encontrado",
                "Instale o FFmpeg para converter em MP3.\n\n"
                "No PowerShell:\nwinget install \"FFmpeg (Essentials Build)\"",
            )
            return

        self.baixando = True
        self.btn.configure(state="disabled", text="Baixando...")
        self.progress.configure(mode="indeterminate")
        self.progress.start()
        self.set_status("Baixando e convertendo...", "#4a9eff")

        thread = threading.Thread(target=self._trabalho_download, args=(url,), daemon=True)
        thread.start()

    def _trabalho_download(self, url: str):
        try:
            import yt_dlp

            garantir_pasta_destino()

            ydl_opts = {
                "format": "bestaudio/best",
                "postprocessors": [{
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": QUALIDADE_MP3,
                }],
                "outtmpl": os.path.join(PASTA_DESTINO, "%(title)s.%(ext)s"),
                "quiet": True,
                "no_warnings": True,
                "noplaylist": True,
                "windowsfilenames": True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                titulo = info.get("title", "audio")

            self.after(0, lambda: self._sucesso(titulo))
        except Exception as e:
            self.after(0, lambda: self._erro(str(e)))

    def _sucesso(self, titulo: str):
        self.baixando = False
        self.progress.stop()
        self.progress.configure(mode="determinate")
        self.progress.set(1)
        self.btn.configure(state="normal", text="Extrair MP3")
        self.set_status(f"Concluído: {titulo}.mp3", "#3dd68c")
        messagebox.showinfo(
            "Sucesso",
            f"MP3 salvo com sucesso!\n\n{titulo}.mp3\n\nPasta:\n{PASTA_DESTINO}",
        )

    def _erro(self, msg: str):
        self.baixando = False
        self.progress.stop()
        self.progress.configure(mode="determinate")
        self.progress.set(0)
        self.btn.configure(state="normal", text="Extrair MP3")
        self.set_status("Erro no download", "#e05555")
        messagebox.showerror("Erro", f"Falha ao processar:\n\n{msg}")


def main():
    # Garante pasta destino (cria se não existir)
    try:
        garantir_pasta_destino()
    except Exception:
        pass

    app = App()

    # Centraliza a janela
    app.update_idletasks()
    w, h = 520, 420
    x = (app.winfo_screenwidth() // 2) - (w // 2)
    y = (app.winfo_screenheight() // 2) - (h // 2)
    app.geometry(f"{w}x{h}+{x}+{y}")

    app.mainloop()


if __name__ == "__main__":
    main()

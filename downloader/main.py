"""A small Windows GUI for downloading content the user is entitled to save."""
import os
import queue
import re
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from urllib.parse import urlparse

import yt_dlp


APP_TITLE = "내 영상 저장"
URL_RE = re.compile(r"^https?://", re.I)


class Downloader(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("640x410")
        self.minsize(560, 380)
        self.configure(bg="#f4f6f4")
        self.events = queue.Queue()
        self.busy = False
        self.output_dir = tk.StringVar(value=os.path.join(os.path.expanduser("~"), "Videos"))
        self.url = tk.StringVar()
        self._build()
        self.after(100, self._poll)

    def _build(self):
        root = tk.Frame(self, bg="#f4f6f4", padx=28, pady=24)
        root.pack(fill="both", expand=True)
        tk.Label(root, text="내 영상 저장", bg="#f4f6f4", fg="#203a32",
                 font=("Malgun Gothic", 22, "bold")).pack(anchor="w")
        tk.Label(root, text="저장 권한이 있는 영상의 주소를 넣어 주세요.", bg="#f4f6f4", fg="#50635c",
                 font=("Malgun Gothic", 10)).pack(anchor="w", pady=(5, 22))

        tk.Label(root, text="영상 주소", bg="#f4f6f4", fg="#263d35",
                 font=("Malgun Gothic", 10, "bold")).pack(anchor="w", pady=(0, 6))
        self.entry = ttk.Entry(root, textvariable=self.url, font=("Segoe UI", 11))
        self.entry.pack(fill="x", ipady=8)

        tk.Label(root, text="저장 위치", bg="#f4f6f4", fg="#263d35",
                 font=("Malgun Gothic", 10, "bold")).pack(anchor="w", pady=(18, 6))
        row = tk.Frame(root, bg="#f4f6f4")
        row.pack(fill="x")
        ttk.Entry(row, textvariable=self.output_dir, state="readonly").pack(side="left", fill="x", expand=True, ipady=7)
        ttk.Button(row, text="폴더 선택", command=self._choose_folder).pack(side="left", padx=(8, 0), ipady=4)

        self.download_btn = ttk.Button(root, text="다운로드 시작", command=self._start)
        self.download_btn.pack(anchor="w", pady=(22, 15), ipadx=16, ipady=7)
        self.progress = ttk.Progressbar(root, mode="determinate", maximum=100)
        self.progress.pack(fill="x")
        self.status = tk.StringVar(value="영상 주소를 붙여넣으면 준비돼요.")
        tk.Label(root, textvariable=self.status, bg="#f4f6f4", fg="#50635c", anchor="w",
                 font=("Malgun Gothic", 9), wraplength=570, justify="left").pack(fill="x", pady=(10, 0))
        self.bind("<Return>", lambda _event: self._start())

    def _choose_folder(self):
        path = filedialog.askdirectory(initialdir=self.output_dir.get(), title="저장 폴더 선택")
        if path:
            self.output_dir.set(path)

    def _start(self):
        if self.busy:
            return
        address = self.url.get().strip()
        parsed = urlparse(address)
        if not URL_RE.match(address) or not parsed.netloc:
            messagebox.showwarning(APP_TITLE, "http:// 또는 https:// 로 시작하는 영상 주소를 넣어 주세요.")
            self.entry.focus_set()
            return
        folder = self.output_dir.get()
        if not os.path.isdir(folder):
            messagebox.showwarning(APP_TITLE, "저장 폴더를 찾을 수 없어요. 다른 폴더를 선택해 주세요.")
            return
        self.busy = True
        self.download_btn.config(state="disabled")
        self.progress.config(value=0)
        self.status.set("영상 정보를 확인하고 있어요…")
        threading.Thread(target=self._download, args=(address, folder), daemon=True).start()

    def _download(self, address, folder):
        def hook(data):
            if data.get("status") == "downloading":
                total = data.get("total_bytes") or data.get("total_bytes_estimate")
                if total:
                    percent = min(100, data.get("downloaded_bytes", 0) * 100 / total)
                    self.events.put(("progress", percent, "영상을 받고 있어요…"))
                else:
                    self.events.put(("status", "영상을 받고 있어요…"))
            elif data.get("status") == "finished":
                self.events.put(("progress", 100, "파일을 마무리하고 있어요…"))

        options = {
            "format": "best[ext=mp4]/best",
            "outtmpl": os.path.join(folder, "%(title).180B [%(id)s].%(ext)s"),
            "noplaylist": True,
            "progress_hooks": [hook],
            "quiet": True,
            "no_warnings": True,
            "retries": 3,
            "fragment_retries": 3,
        }
        try:
            with yt_dlp.YoutubeDL(options) as ydl:
                info = ydl.extract_info(address, download=True)
            title = info.get("title", "영상") if info else "영상"
            self.events.put(("done", f"저장했어요: {title}"))
        except yt_dlp.utils.DownloadError as exc:
            detail = str(exc).split("\\n", 1)[0]
            self.events.put(("error", f"받을 수 없어요. 주소와 접근 권한을 확인해 주세요.\n{detail[:300]}"))
        except Exception as exc:
            self.events.put(("error", f"다운로드하지 못했어요. 잠시 후 다시 시도해 주세요.\n{str(exc)[:250]}"))

    def _poll(self):
        try:
            while True:
                event = self.events.get_nowait()
                if event[0] == "progress":
                    self.progress.config(value=event[1])
                    self.status.set(event[2])
                elif event[0] == "status":
                    self.status.set(event[1])
                else:
                    self.busy = False
                    self.download_btn.config(state="normal")
                    self.status.set(event[1])
                    if event[0] == "error":
                        messagebox.showerror(APP_TITLE, event[1])
                    else:
                        self.progress.config(value=100)
        except queue.Empty:
            pass
        self.after(100, self._poll)


if __name__ == "__main__":
    Downloader().mainloop()

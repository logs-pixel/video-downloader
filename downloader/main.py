import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from urllib.parse import urlparse, unquote
from urllib.request import Request, urlopen

APP_TITLE = "영상 다운로더"
CHUNK = 1024 * 256
VIDEO_TYPES = ("video/", "application/octet-stream", "application/x-mpegurl")


def filename_from(url, headers):
    cd = headers.get("Content-Disposition", "")
    if "filename=" in cd:
        name = cd.split("filename=", 1)[1].strip().strip('"').split(";")[0]
        if name:
            return os.path.basename(unquote(name))
    name = os.path.basename(unquote(urlparse(url).path))
    return name or "video.mp4"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("560x240")
        self.resizable(False, False)
        self.busy = False

        frame = ttk.Frame(self, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="영상 파일 링크를 붙여넣으세요", font=("Malgun Gothic", 12, "bold")).pack(anchor="w")
        ttk.Label(frame, text="예: https://example.com/video.mp4", foreground="#666").pack(anchor="w", pady=(2, 10))

        self.url_var = tk.StringVar()
        self.entry = ttk.Entry(frame, textvariable=self.url_var, width=70)
        self.entry.pack(fill="x")
        self.entry.bind("<Return>", lambda e: self.start())

        self.button = ttk.Button(frame, text="다운로드", command=self.start)
        self.button.pack(anchor="e", pady=10)

        self.progress = ttk.Progressbar(frame, mode="determinate")
        self.progress.pack(fill="x")
        self.status = ttk.Label(frame, text="")
        self.status.pack(anchor="w", pady=(6, 0))

    def start(self):
        if self.busy:
            return
        url = self.url_var.get().strip()
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            messagebox.showwarning(APP_TITLE, "http:// 또는 https:// 로 시작하는 링크를 넣어 주세요.")
            return
        self.busy = True
        self.button.config(state="disabled")
        self.status.config(text="연결하는 중이에요...")
        threading.Thread(target=self.download, args=(url,), daemon=True).start()

    def download(self, url):
        try:
            req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urlopen(req, timeout=30) as res:
                ctype = res.headers.get("Content-Type", "")
                if not ctype.startswith(VIDEO_TYPES):
                    self.after(0, self.finish, None, f"영상 파일 링크가 아니에요. (종류: {ctype or '알 수 없음'})")
                    return
                total = int(res.headers.get("Content-Length", 0) or 0)
                name = filename_from(url, res.headers)
                self.after(0, self.ask_path, res, name, total)
        except Exception as exc:
            self.after(0, self.finish, None, f"다운로드하지 못했어요: {exc}")

    def ask_path(self, res, name, total):
        path = filedialog.asksaveasfilename(initialfile=name, defaultextension=os.path.splitext(name)[1] or ".mp4")
        if not path:
            res.close()
            self.finish(None, "취소했어요.")
            return
        self.status.config(text="받는 중이에요...")
        self.progress.config(maximum=total or 100, value=0)
        threading.Thread(target=self.save, args=(res, path, total), daemon=True).start()

    def save(self, res, path, total):
        done = 0
        try:
            with res, open(path, "wb") as f:
                while True:
                    chunk = res.read(CHUNK)
                    if not chunk:
                        break
                    f.write(chunk)
                    done += len(chunk)
                    self.after(0, self.progress.config, {"value": done if total else 0})
            self.after(0, self.finish, path, "저장했어요.")
        except Exception as exc:
            self.after(0, self.finish, None, f"저장하지 못했어요: {exc}")

    def finish(self, path, message):
        self.busy = False
        self.button.config(state="normal")
        self.status.config(text=message)
        if path:
            self.progress.config(value=self.progress["maximum"])


if __name__ == "__main__":
    App().mainloop()

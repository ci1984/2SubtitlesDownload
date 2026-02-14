import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
from pathlib import Path

from services.audio_extractor import AudioExtractor
from services.subtitle_generator import SubtitleGenerator
from services.subtitle_formatter import SubtitleFormatter


class SubtitleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("视频字幕生成器")
        self.root.geometry("800x650")

        self.audio_extractor = AudioExtractor()
        self.subtitle_generator = SubtitleGenerator()
        self.subtitle_formatter = SubtitleFormatter()

        self.video_path = None
        self.subtitles = None

        self.setup_ui()

    def setup_ui(self):
        # 主容器
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill="both", expand=True)

        # 1. 文件选择
        file_frame = ttk.LabelFrame(main_frame, text="选择视频文件", padding="10")
        file_frame.pack(fill="x", pady=5)

        self.file_label = ttk.Label(file_frame, text="未选择文件", width=70, anchor="w")
        self.file_label.pack(side="left", padx=5)
        ttk.Button(file_frame, text="浏览...", command=self.select_file, width=12).pack(side="left")

        # 2. 设置
        settings_frame = ttk.LabelFrame(main_frame, text="设置", padding="10")
        settings_frame.pack(fill="x", pady=5)

        row1 = ttk.Frame(settings_frame)
        row1.pack(fill="x", pady=2)

        ttk.Label(row1, text="模型:").pack(side="left", padx=5)
        self.model_var = tk.StringVar(value="base")
        ttk.Combobox(row1, textvariable=self.model_var,
                    values=["tiny", "base", "small", "medium", "large"],
                    state="readonly", width=12).pack(side="left", padx=5)

        ttk.Label(row1, text="语言:").pack(side="left", padx=5)
        self.lang_var = tk.StringVar(value="auto")
        ttk.Combobox(row1, textvariable=self.lang_var,
                    values=["auto", "zh", "en", "ja", "ko"],
                    state="readonly", width=8).pack(side="left", padx=5)

        ttk.Label(row1, text="格式:").pack(side="left", padx=5)
        self.format_var = tk.StringVar(value="srt")
        ttk.Radiobutton(row1, text="SRT", variable=self.format_var, value="srt").pack(side="left")
        ttk.Radiobutton(row1, text="VTT", variable=self.format_var, value="vtt").pack(side="left")
        ttk.Radiobutton(row1, text="TXT", variable=self.format_var, value="txt").pack(side="left")

        # 3. 进度
        progress_frame = ttk.LabelFrame(main_frame, text="进度", padding="10")
        progress_frame.pack(fill="x", pady=5)

        self.status_label = ttk.Label(progress_frame, text="就绪")
        self.status_label.pack(anchor="w")

        self.progress_bar = ttk.Progressbar(progress_frame, mode="indeterminate")
        self.progress_bar.pack(fill="x", pady=5)

        # 4. 预览
        preview_frame = ttk.LabelFrame(main_frame, text="字幕预览", padding="10")
        preview_frame.pack(fill="both", expand=True, pady=5)

        self.preview_text = scrolledtext.ScrolledText(preview_frame, height=10, wrap="word")
        self.preview_text.pack(fill="both", expand=True)

        # 5. 按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill="x", pady=10)

        self.generate_btn = ttk.Button(button_frame, text="生成字幕",
                                       command=self.generate_subtitles, width=15)
        self.generate_btn.pack(side="left", padx=5)

        self.export_btn = ttk.Button(button_frame, text="导出字幕",
                                     command=self.export_subtitles,
                                     state="disabled", width=15)
        self.export_btn.pack(side="left", padx=5)

    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="选择视频文件",
            filetypes=[("视频文件", "*.mp4 *.mkv *.avi *.mov"), ("所有文件", "*.*")]
        )
        if file_path:
            self.video_path = file_path
            self.file_label.config(text=Path(file_path).name)
            self.status_label.config(text=f"已选择: {Path(file_path).name}")

    def generate_subtitles(self):
        if not self.video_path:
            messagebox.showwarning("警告", "请先选择视频文件")
            return

        self.progress_bar.start()
        self.generate_btn.config(state="disabled")
        self.preview_text.delete("1.0", "end")

        def process():
            try:
                # 提取音频
                self.root.after(0, lambda: self.status_label.config(text="正在提取音频..."))
                audio_path = self.audio_extractor.extract(self.video_path)

                # 生成字幕
                self.root.after(0, lambda: self.status_label.config(text="正在生成字幕（可能需要几分钟）..."))
                model_size = self.model_var.get()
                language = None if self.lang_var.get() == "auto" else self.lang_var.get()
                self.subtitles = self.subtitle_generator.generate(audio_path, model_size, language)

                # 显示预览
                preview = "\n".join([f"{s['start']:.2f}s - {s['end']:.2f}s: {s['text']}"
                                    for s in self.subtitles[:20]])
                if len(self.subtitles) > 20:
                    preview += f"\n\n... 共 {len(self.subtitles)} 条字幕"

                self.root.after(0, lambda p=preview: self.preview_text.insert("1.0", p))
                self.root.after(0, lambda: self.status_label.config(text=f"字幕生成完成！共 {len(self.subtitles)} 条"))
                self.root.after(0, lambda: self.export_btn.config(state="normal"))

            except Exception as e:
                error_msg = str(e)
                self.root.after(0, lambda msg=error_msg: messagebox.showerror("错误", f"生成失败:\n{msg}"))
                self.root.after(0, lambda: self.status_label.config(text="生成失败"))
            finally:
                self.root.after(0, self.progress_bar.stop)
                self.root.after(0, lambda: self.generate_btn.config(state="normal"))

        threading.Thread(target=process, daemon=True).start()

    def export_subtitles(self):
        if not self.subtitles:
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=f".{self.format_var.get()}",
            filetypes=[(f"{self.format_var.get().upper()} 文件", f"*.{self.format_var.get()}")]
        )

        if file_path:
            try:
                self.subtitle_formatter.export(self.subtitles, file_path, self.format_var.get())
                messagebox.showinfo("成功", f"字幕已导出到:\n{file_path}")
                self.status_label.config(text=f"已导出: {Path(file_path).name}")
            except Exception as e:
                messagebox.showerror("错误", f"导出失败: {str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SubtitleApp(root)
    root.mainloop()

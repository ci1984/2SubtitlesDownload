class SubtitleFormatter:
    def export(self, subtitles, output_path, format_type):
        if format_type == "srt":
            self._export_srt(subtitles, output_path)
        elif format_type == "vtt":
            self._export_vtt(subtitles, output_path)
        elif format_type == "txt":
            self._export_txt(subtitles, output_path)

    def _export_srt(self, subtitles, output_path):
        with open(output_path, 'w', encoding='utf-8') as f:
            for i, sub in enumerate(subtitles, 1):
                start = self._format_time_srt(sub['start'])
                end = self._format_time_srt(sub['end'])
                f.write(f"{i}\n")
                f.write(f"{start} --> {end}\n")
                f.write(f"{sub['text']}\n\n")

    def _export_vtt(self, subtitles, output_path):
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("WEBVTT\n\n")
            for sub in subtitles:
                start = self._format_time_vtt(sub['start'])
                end = self._format_time_vtt(sub['end'])
                f.write(f"{start} --> {end}\n")
                f.write(f"{sub['text']}\n\n")

    def _export_txt(self, subtitles, output_path):
        with open(output_path, 'w', encoding='utf-8') as f:
            for sub in subtitles:
                f.write(f"{sub['text']}\n")

    def _format_time_srt(self, seconds):
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"

    def _format_time_vtt(self, seconds):
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millis:03d}"

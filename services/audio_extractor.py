import ffmpeg
from pathlib import Path


class AudioExtractor:
    def __init__(self):
        self.output_dir = Path("temp")
        self.output_dir.mkdir(exist_ok=True)

    def extract(self, video_path):
        video_path = Path(video_path)
        audio_path = self.output_dir / f"{video_path.stem}.wav"

        ffmpeg.input(str(video_path)).output(
            str(audio_path),
            acodec='pcm_s16le',
            ac=1,
            ar='16k'
        ).overwrite_output().run(quiet=True)

        return str(audio_path)

import whisper


class SubtitleGenerator:
    def __init__(self):
        self.model = None
        self.current_model_size = None

    def generate(self, audio_path, model_size="base", language=None):
        if self.model is None or self.current_model_size != model_size:
            self.model = whisper.load_model(model_size)
            self.current_model_size = model_size

        result = self.model.transcribe(audio_path, language=language)

        subtitles = []
        for segment in result['segments']:
            subtitles.append({
                'start': segment['start'],
                'end': segment['end'],
                'text': segment['text'].strip()
            })

        return subtitles

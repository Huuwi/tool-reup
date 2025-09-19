import pathlib, wave, tempfile, re
import srt
from datetime import timedelta
from pydub import AudioSegment
from piper import PiperVoice   # dùng trực tiếp API

# ==== CẤU HÌNH ====
SRT_PATH    = pathlib.Path(r"D:\work\test\output_vn.srt")
OUT_MP3     = pathlib.Path(r"D:\work\test\output_mp3.mp3")
MODEL_PATH  = pathlib.Path(r"D:\work\test\model\vi_VN-vais1000-medium.onnx")
USE_CUDA    = False         # đặt True nếu đã cài CUDA chuẩn
SAMPLE_RATE = 22050
GAIN_DB     = 0.0
# ==================

def to_ms(td: timedelta) -> int:
    return int(td.total_seconds() * 1000)

def main():
    # Load voice 1 lần
    voice = PiperVoice.load(str(MODEL_PATH), use_cuda=USE_CUDA)

    subs = list(srt.parse(SRT_PATH.read_text(encoding="utf-8")))
    if not subs:
        raise SystemExit("SRT trống hoặc lỗi")

    final_audio = AudioSegment.silent(duration=0, frame_rate=SAMPLE_RATE)
    cursor_ms = 0

    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir = pathlib.Path(tmpdir)

        for i, sub in enumerate(subs, 1):
            # Lọc ký tự lạ để tránh UnicodeError
            text = re.sub(r'[^\x00-\x7F\u00A0-\uFFFF]+', '', sub.content).strip()
            if not text:
                continue

            start_ms = to_ms(sub.start)
            if start_ms > cursor_ms:
                final_audio += AudioSegment.silent(duration=start_ms - cursor_ms,
                                                   frame_rate=SAMPLE_RATE)
                cursor_ms = start_ms

            seg_wav = tmpdir / f"seg_{i:04d}.wav"
            # Gọi Piper trực tiếp, xuất WAV (ép đường dẫn sang chuỗi!)
            with wave.open(str(seg_wav), "wb") as wf:
                voice.synthesize_wav(text, wf)

            seg_audio = AudioSegment.from_wav(str(seg_wav)).set_frame_rate(SAMPLE_RATE)
            final_audio += seg_audio
            cursor_ms += len(seg_audio)

    if GAIN_DB:
        final_audio = final_audio.apply_gain(GAIN_DB)

    final_audio.set_channels(1).export(str(OUT_MP3), format="mp3", bitrate="192k")
    print("Done:", OUT_MP3)

if __name__ == "__main__":
    main()

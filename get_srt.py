import whisper
import torch

# ==== CẤU HÌNH TRỰC TIẾP ====
INPUT_FILE  = r"D:\work\test\original_audio\daubuoi.mp4"      # đường dẫn video/âm thanh
OUTPUT_SRT  = r"D:\work\test\output.srt"     # file phụ đề xuất ra
MODEL_SIZE  = "medium"                        # small / medium / large
LANGUAGE    = "zh"                           # mã ngôn ngữ ISO-639-1
# ============================

# ---- Kiểm tra GPU ----
if not torch.cuda.is_available():
    raise RuntimeError("GPU chưa sẵn sàng. Kiểm tra driver/CUDA.")

print("GPU detected:", torch.cuda.get_device_name(0))

# ---- Tải model Whisper ----
model = whisper.load_model(MODEL_SIZE).to("cuda")

print("Đang nhận dạng...")
result = model.transcribe(INPUT_FILE, language=LANGUAGE)

# ---- Chuyển sang SRT ----
def to_srt(segments):
    def ts(t):
        h = int(t//3600)
        m = int((t%3600)//60)
        s = int(t%60)
        ms = int((t - int(t))*1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"
    lines = []
    for i, seg in enumerate(segments, start=1):
        lines.append(f"{i}")
        lines.append(f"{ts(seg['start'])} --> {ts(seg['end'])}")
        lines.append(seg['text'].strip())
        lines.append("")
    return "\n".join(lines)

with open(OUTPUT_SRT, "w", encoding="utf-8") as f:
    f.write(to_srt(result["segments"]))

print(f"Hoàn tất. Phụ đề lưu tại: {OUTPUT_SRT}")

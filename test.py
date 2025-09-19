import tiktoken

# Đường dẫn đến file SRT của bạn
file_path = "./output.srt"

# Đọc toàn bộ nội dung file
with open(file_path, "r", encoding="utf-8") as f:
    text = f.read()

# Tính số token
enc = tiktoken.encoding_for_model("gpt-4")
print(len(enc.encode(text)))

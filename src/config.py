import os

DATA_DIR = "data" # nơi lưu dữ file PDF gốc để AI đọc
VECTOR_DIR = "vectorstore" #thư mục chứa bộ nhớ của AI sau khi đã số hóa tài liệu thành vector
#LLM_MODEL = "llama3:8b" # sử dụng mô hình LLM là llama3 để tạo câu trả lời cuối cùng, có thể thay bằng các mô hình khác
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2" # mô hình dùng để biến văn bản thành còn số để máy tính hiểu được ý nghĩa
CROSS_ENCODER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2" # mô hình chuyên dụng để chấm điểm và xếp hạng lại các đoạn văn
CHUNK_SIZE = 1500 #độ dài tối đa của 
CHUNK_OVERLAP = 300
TOP_K_RESULTS = 10
FINAL_TOP_K = 5

LLM_MODEL = "models/gemini-2.5-flash"

GOOGLE_API_KEY = "AIzaSyAYLX5ZA6fGrgbdg8NwRVpNEpvvWHZPHLI"    # Thêm API Key của bạn từ Google AI Studio
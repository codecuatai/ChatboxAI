#2
from langchain_ollama import OllamaLLM
from langchain_huggingface import HuggingFaceEmbeddings
from sentence_transformers import CrossEncoder
from .config import LLM_MODEL, EMBED_MODEL, CROSS_ENCODER_MODEL
import torch

from langchain_google_genai import ChatGoogleGenerativeAI 
from .config import LLM_MODEL, GOOGLE_API_KEY, EMBED_MODEL, CROSS_ENCODER_MODEL

print("🚀 Đang khởi tạo các models...")

# llm = OllamaLLM(
#     model=LLM_MODEL,
#     temperature=0.2,
#     top_p=0.9,
#     num_ctx=8192
# ) #khởi tạo mô hình ngôn ngữ LLM

llm = ChatGoogleGenerativeAI(
    model=LLM_MODEL,
    google_api_key=GOOGLE_API_KEY,
    temperature=0.2,
    # top_p=0.9, # Các tham số này có thể điều chỉnh tùy chọn
)

print(f"📊 Đang tải Cross-Encoder: {CROSS_ENCODER_MODEL}")
cross_encoder = CrossEncoder(CROSS_ENCODER_MODEL) #khởi tạo mô hình xếp hạng

embeddings = HuggingFaceEmbeddings(
    model_name=EMBED_MODEL,
    model_kwargs={'device': 'cpu'},
    encode_kwargs={'normalize_embeddings': True, 'batch_size': 128}
) # khởi tạo mô hình nhúng

print("✅ Hoàn tất khởi tạo models!")
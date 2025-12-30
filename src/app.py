#5
import os
import gradio as gr
from .config import VECTOR_DIR
from .vectorstore import build_vectorstore_improved, load_vectorstore_improved
from .retriever import HybridRetriever
from .qa_pipeline import ask_ai_improved

print("\n🚀 ĐANG KHỞI TẠO HỆ THỐNG...")

if not os.path.exists(VECTOR_DIR) or not os.listdir(VECTOR_DIR):
    db, all_chunks = build_vectorstore_improved()
else:
    db, all_chunks = load_vectorstore_improved()

if db is None or not all_chunks:
    raise SystemExit("❌ Không thể khởi tạo hệ thống!")

print("\n🔧 Đang khởi tạo Hybrid Retriever...")
hybrid_retriever = HybridRetriever(db, all_chunks)
print("\n✅ HỆ THỐNG SẴN SÀNG!\n")

def chat_interface(message, history):
    return ask_ai_improved(message, hybrid_retriever)

gr.ChatInterface(
    fn=chat_interface,
    title="🤖 Offline AI Chatbox (Ollama + Transformers)",
    description="Chatbox AI đọc hiểu tài liệu PDF hoàn toàn offline, có xử lý dữ liệu & log kiểm tra.",
    textbox=gr.Textbox(placeholder="Nhập câu hỏi của bạn..."),
).launch()


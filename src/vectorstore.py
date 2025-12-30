#3
import os
from typing import List
from langchain_community.vectorstores import FAISS
from .config import DATA_DIR, VECTOR_DIR
from .models import embeddings
from .chunking import smart_chunking

from langchain_community.document_loaders import (
    PyPDFLoader, 
    Docx2txtLoader, 
    TextLoader, 
    UnstructuredWordDocumentLoader, # Thêm cái này
    CSVLoader
)

def get_loader(file_path: str):
    """Tự động chọn Loader phù hợp cho các file hiện đại."""
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.pdf':
        return PyPDFLoader(file_path)
    elif ext == '.docx': # .doc cũ đã được convert sang .docx
        return Docx2txtLoader(file_path)
    elif ext == '.txt':
        return TextLoader(file_path, encoding='utf-8')
    elif ext == '.csv':
        return CSVLoader(file_path)
    return None

def build_vectorstore_improved():
    """Đọc TẤT CẢ các file trong thư mục data/ và tạo vectorstore."""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"⚠️ Thư mục {DATA_DIR} trống. Hãy bỏ file vào đây.")
        return None, []

    all_documents = []
    
    # Quét toàn bộ thư mục data
    for filename in os.listdir(DATA_DIR):
        file_path = os.path.join(DATA_DIR, filename)
        loader = get_loader(file_path)
        
        if loader:
            try:
                print(f"📄 Đang nạp file: {filename}")
                docs = loader.load()
                # Gán thêm metadata để AI biết nguồn gốc file
                for doc in docs:
                    doc.metadata["source_file"] = filename
                all_documents.extend(docs)
            except Exception as e:
                print(f"❌ Lỗi khi đọc file {filename}: {e}")

    if not all_documents:
        print("❌ Không có tài liệu nào để xử lý!")
        return None, []

    # Chia nhỏ văn bản (sử dụng hàm smart_chunking của bạn)
    chunks = smart_chunking(all_documents)

    # Tạo bộ lưu trữ Vector (FAISS)
    print("🧠 Đang tạo Vector Store (có thể mất vài phút)...")
    db = FAISS.from_documents(chunks, embeddings)
    db.save_local(VECTOR_DIR)
    print(f"✅ Đã lưu bộ nhớ tại {VECTOR_DIR}")
    
    return db, chunks

def load_vectorstore_improved():
    """Tải lại bộ nhớ đã lưu hoặc tạo mới nếu không tìm thấy."""
    # Đường dẫn đến file mục lục của FAISS
    faiss_index_file = os.path.join(VECTOR_DIR, "index.faiss")
    
    if os.path.exists(faiss_index_file):
        try:
            print("💾 Đang tải bộ nhớ từ ổ đĩa...")
            db = FAISS.load_local(
                VECTOR_DIR, 
                embeddings, 
                allow_dangerous_deserialization=True
            )
            # Quan trọng: BM25 cần danh sách chunks (văn bản thô) để hoạt động.
            # Vì FAISS không lưu văn bản gốc trực tiếp một cách dễ truy cập,
            # cách tốt nhất là build lại để lấy chunks cho BM25.
            return build_vectorstore_improved() 
        except Exception as e:
            print(f"⚠️ Lỗi khi đọc bộ nhớ: {e}. Đang tiến hành tạo mới...")
            return build_vectorstore_improved()
    else:
        print("🔍 Không tìm thấy bộ nhớ cũ. Đang quét thư mục data...")
        return build_vectorstore_improved()
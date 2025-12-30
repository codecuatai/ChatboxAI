#4
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .config import CHUNK_SIZE, CHUNK_OVERLAP

def smart_chunking(docs: List) -> List:
    print("✂️ Đang áp dụng Smart Chunking...")
    legal_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[
            "\nĐiều ",
            "\nChương ",
            "\nMục ",
            "\nKhoản ",
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ],
        length_function=len,
        is_separator_regex=False
    ) #chia văn bản thông

    chunks = []

    for doc in docs:
        protected_text = doc.page_content.replace('\na.', '<LIST_a>') \
                                         .replace('\nb.', '<LIST_b>') \
                                         .replace('\nc.', '<LIST_c>')
        doc_chunks = legal_splitter.split_text(protected_text)
        for chunk_text in doc_chunks:
            restored = chunk_text.replace('<LIST_a>', '\na.') \
                                 .replace('<LIST_b>', '\nb.') \
                                 .replace('<LIST_c>', '\nc.')
            new_doc = type(doc)(
                page_content=restored,
                metadata=doc.metadata.copy()
            )
            chunks.append(new_doc)
    print(f"✅ Đã tạo {len(chunks)} chunks thông minh")
    return chunks


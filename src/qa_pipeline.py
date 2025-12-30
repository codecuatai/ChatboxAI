
from typing import List
from .models import llm
from .config import TOP_K_RESULTS, FINAL_TOP_K
from .question_analysis import analyze_question_complexity
from .query_expansion import expand_query
from .rerank import advanced_rerank
from .prompting import create_advanced_prompt

def ask_ai_improved(question: str, hybrid_retriever) -> str:
    if not question.strip():
        return "⚠️ Bạn chưa nhập câu hỏi."
    print(f"\n{'='*70}")
    print(f"💬 CÂU HỎI: {question}")
    print(f"{'='*70}")
    analysis = analyze_question_complexity(question, llm)
    question_type = analysis['question_type']
    queries = expand_query(question, llm)
    all_docs: List = []
    seen = set()
    for query in queries:
        docs = hybrid_retriever.search(query, k=TOP_K_RESULTS, alpha=0.6)
        for doc in docs:
            content_hash = hash(doc.page_content)
            if content_hash not in seen:
                all_docs.append(doc)
                seen.add(content_hash)
    print(f"📚 Tìm thấy {len(all_docs)} documents từ hybrid search")
    if not all_docs:
        return "❌ Không tìm thấy thông tin liên quan trong tài liệu."
    final_docs = advanced_rerank(question, all_docs, top_k=FINAL_TOP_K)
    context_parts = []
    for i, doc in enumerate(final_docs, 1):
        meta = doc.metadata
        source = f"[📄 {meta.get('source_file', 'N/A')}, Trang {meta.get('page_number', 'N/A')}]"
        context_parts.append(f"{source}\n{doc.page_content}")
    context = "\n\n---\n\n".join(context_parts)
    prompt = create_advanced_prompt(question, context, question_type)
    print("🤖 Đang tạo câu trả lời...")
    try:
        response = llm.invoke(prompt)
        answer = response.content if hasattr(response, 'content') else response
        print("✅ Hoàn tất!\n")
        return answer
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return "Đã xảy ra lỗi khi tạo câu trả lời. Vui lòng thử lại."


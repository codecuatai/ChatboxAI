#3
from typing import List
from .models import llm

def expand_query(question: str, llm_model=llm) -> List[str]:
    print("🔍 Đang mở rộng câu hỏi...")
    expansion_prompt = f"""Tạo 2 cách diễn đạt khác cho câu hỏi sau, giữ nguyên ý nghĩa:

Câu hỏi: {question}

Yêu cầu:
- Sử dụng từ đồng nghĩa
- Thay đổi cấu trúc câu
- Mỗi biến thể 1 dòng, không đánh số

Biến thể:"""
    try:
        response = llm_model.invoke(expansion_prompt)
        variants = [line.strip() for line in response.split('\n')
                    if line.strip() and len(line.strip()) > 10]
        result = [question] + variants[:2]
        print(f"✅ Đã mở rộng thành {len(result)} câu hỏi:")
        for i, q in enumerate(result, 1):
            print(f"   {i}. {q}")
        return result
    except:
        return [question]



import re, json
from typing import Dict, Any
from .models import llm

def analyze_question_complexity(question: str, llm_model=llm) -> Dict[str, Any]:
    print("🧠 Đang phân tích câu hỏi...")
    analysis_prompt = f"""Phân tích câu hỏi sau:

"{question}"

Trả lời theo format JSON (chỉ JSON, không giải thích):
{{
    "is_complex": true/false,
    "question_type": "simple/comparative/sequential/conditional",
    "keywords": ["từ khóa 1", "từ khóa 2"]
}}

JSON:"""
    try:
        res = llm_model.invoke(analysis_prompt)
        # Lấy nội dung văn bản từ Gemini Object
        response_text = res.content if hasattr(res, 'content') else str(res)
        
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            result = json.loads(json_match.group())
            result = json.loads(json_match.group())
        else:
            result = {'is_complex': False, 'question_type': 'simple', 'keywords': []}
        print(f"✅ Loại câu hỏi: {result['question_type']}")
        return result
    except Exception as e:
        print(f"⚠️ Lỗi phân tích: {e}")
        return {'is_complex': False, 'question_type': 'simple', 'keywords': []}


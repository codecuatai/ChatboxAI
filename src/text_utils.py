#làm sạch văn bản trước khi xử lý
import re

def clean_text(text: str) -> str:
    if not text or not text.strip():
        return ""
    text = re.sub(r'^\d+\s+', '', text, flags=re.MULTILINE)
    text = re.sub(r'(\w+)-\s*\n\s*(\w+)', r'\1\2', text)
    text = re.sub(r'(?<!\n)\n(?!\n)', ' ', text)
    text = re.sub(r'\n{2,}', '\n\n', text)
    text = re.sub(r'[^\w\s\.,;:!?\-$$\"\'\À-ỹ\n]', ' ', text)
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r' +\n', '\n', text)
    text = re.sub(r'\n +', '\n', text)
    text = re.sub(r'\s+([.,;:!?])', r'\1', text)
    return text.strip()


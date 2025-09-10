import re
import string

def clean_text(text: str) -> str:
    """Membersihkan teks dari angka, tanda baca, dan ubah ke lowercase"""
    text = text.lower()
    text = re.sub(r'\d+', '', text)  # hapus angka
    text = text.translate(str.maketrans('', '', string.punctuation))  # hapus tanda baca
    text = text.strip()
    return text

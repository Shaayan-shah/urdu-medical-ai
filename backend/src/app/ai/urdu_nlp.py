"""
Urdu Natural Language Processing Engine for Clinical Text
Provides text normalization, diacritic stripping, Roman-to-Nastaliq matching,
and clinical symptom token extraction.
"""

import re
from typing import List, Set, Dict

# Roman Urdu to Standard Urdu Medical Lexicon
ROMAN_TO_URDU_MAP: Dict[str, str] = {
    "sar dard": "سر درد",
    "bukhar": "بخار",
    "khansi": "کھانسی",
    "seene me dard": "سینے میں درد",
    "saans": "سانس",
    "pait dard": "پیٹ میں درد",
    "ulti": "الٹی",
    "matli": "متلی",
    "dast": "دست",
    "chakkar": "چکر آنا",
    "gala": "گلے میں درد",
    "thakawat": "تھکاوٹ",
    "sugar": "ذیابیطس",
    "high bp": "ہائی بلڈ پریشر",
    "kharish": "خارش",
    "jodon ka dard": "جوڑوں کا درد"
}

# Urdu Stopwords to filter
URDU_STOPWORDS: Set[str] = {
    "ہے", "ہیں", "تھا", "تھی", "تھے", "کا", "کی", "کے", "کو", "نے", "میں", "سے", "پر", "اور", "یا", "بھی", "یہ", "وہ"
}


def normalize_urdu_text(text: str) -> str:
    """Normalize Urdu text by removing diacritics (Airaab) and unifying character variants."""
    if not text:
        return ""
    
    # Lowercase if contains English/Roman characters
    text = text.strip()
    
    # Remove Urdu diacritics (Zabar, Zer, Pesh, Tanween, etc.)
    airaab_pattern = re.compile(r'[\u064B-\u065F\u0670]')
    text = airaab_pattern.sub('', text)
    
    # Normalize character variants
    text = text.replace('ي', 'ی').replace('ى', 'ی').replace('ك', 'ک').replace('ة', 'ہ').replace('ۀ', 'ہ')
    text = text.replace('ﺁ', 'آ').replace('ٱ', 'ا')
    
    # Clean excessive whitespace and punctuation
    text = re.sub(r'[\r\n\t]+', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def extract_symptom_tokens(text: str) -> List[str]:
    """Extract recognized symptom tokens and clinical terms from raw Urdu/Roman text."""
    normalized = normalize_urdu_text(text)
    lower_raw = text.lower()
    
    found_tokens: List[str] = []
    
    # Check Roman mappings
    for roman_key, urdu_val in ROMAN_TO_URDU_MAP.items():
        if roman_key in lower_raw or urdu_val in normalized:
            if urdu_val not in found_tokens:
                found_tokens.append(urdu_val)
                
    return found_tokens

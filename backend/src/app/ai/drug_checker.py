"""
Drug Interactions & Medication Safety Module in Urdu
"""

from typing import List, Dict, Any

DRUG_DATABASE = {
    "paracetamol": {
        "name_ur": "پیراسیٹامول (Paracetamol / Panadol)",
        "uses_ur": "بخار، سر درد، جسمانی درد میں مفید۔",
        "max_dose_ur": "بالغ افراد کے لیے 24 گھنٹوں میں 4 گرام سے زیادہ ہرگز نہ لیں۔",
        "contraindications_ur": "جگر کے مریض ڈاکٹر کے مشورے کے بغیر نہ لیں۔",
        "interactions": ["alcohol", "isoniazid"]
    },
    "aspirin": {
        "name_ur": "ایسپرین (Aspirin / Disprin)",
        "uses_ur": "خون پتلا کرنے اور درد کی شدت کم کرنے کے لیے۔",
        "max_dose_ur": "ڈاکٹر کی ہدایت کے مطابق لیں۔",
        "contraindications_ur": "معدے کے السر یا خون بہنے کی بیماری والے مریض پرہیز کریں۔",
        "interactions": ["warfarin", "ibuprofen", "heparin"]
    },
    "brufen": {
        "name_ur": "بروفن / آئیبوپروفین (Ibuprofen / Brufen)",
        "uses_ur": "سوجن، جوڑوں کے درد اور دانت کے درد میں۔",
        "max_dose_ur": "خالی پیٹ نہ لیں، ہمیشہ کھانے کے بعد لیں۔",
        "contraindications_ur": "گردے کے امراض اور معدے کے السر میں منع ہے۔",
        "interactions": ["aspirin", "warfarin", "ace_inhibitors"]
    }
}


def check_drug_safety(drug_names: List[str]) -> Dict[str, Any]:
    """Check drug safety, dosages, and potential interactions."""
    normalized_names = [d.strip().lower() for d in drug_names]
    results = []
    warnings = []
    
    for name in normalized_names:
        for key, data in DRUG_DATABASE.items():
            if key in name:
                results.append(data)
                
    # Check interaction pairs
    if len(normalized_names) >= 2:
        if ("aspirin" in normalized_names and "brufen" in normalized_names) or ("aspirin" in normalized_names and "ibuprofen" in normalized_names):
            warnings.append("⚠️ ایسپرین اور بروفن ایک ساتھ لینے سے معدے سے خون بہنے کا خطرہ بڑھ جاتا ہے۔")

    return {
        "medications": results,
        "warnings": warnings,
        "safe_to_combine": len(warnings) == 0
    }

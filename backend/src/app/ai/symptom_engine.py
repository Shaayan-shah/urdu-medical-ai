"""
Clinical Symptom Inference & Triage Engine
Evaluates symptom combinations, determines clinical severity levels,
and maps patients to appropriate medical specialties.
"""

from typing import List, Dict, Any

DISEASE_RULES = [
    {
        "disease_ur": "دل کا عارضہ / سینے کا درد (Angina / Cardiac Risk)",
        "disease_en": "Coronary Artery Disease / Angina",
        "specialist_ur": "ماہر امراض قلب (Cardiologist)",
        "urgency": "EMERGENCY",
        "key_symptoms": ["سینے میں درد", "سانس", "چکر آنا", "دل میں درد", "سینے پر بوجھ"],
        "advice_ur": "فوری طور پر قریبی ایمرجنسی یا ماہر امراض قلب سے رجوع کریں۔ کسی قسم کی جسمانی مشقت نہ کریں۔",
        "red_flags": ["سینے پر شدید دباؤ", "درد کا بائیں بازو یا جبڑے میں پھیلنا", "پسینے کے ساتھ گھبراہٹ"]
    },
    {
        "disease_ur": "نمونیا یا شدید تنفسی انفیکشن (Pneumonia / Respiratory Infection)",
        "disease_en": "Pneumonia / Acute Respiratory Infection",
        "specialist_ur": "ماہر امراض سینہ و پھیپھڑے (Pulmonologist)",
        "urgency": "HIGH",
        "key_symptoms": ["کھانسی", "بخار", "سانس", "سینے میں درد"],
        "advice_ur": "سینے کا ایکسرے اور خون کا ٹیسٹ کروائیں۔ اینٹی بائیوٹک کا استعمال صرف ڈاکٹر کے مشورے سے کریں۔",
        "red_flags": ["سانس لینے میں شدید دشواری", "ہونٹوں کا نیلا ہونا", "تیز بخار کے ساتھ ہذیان"]
    },
    {
        "disease_ur": "موسمی فلو اور وائرل انفیکشن (Viral Flu / Upper Respiratory)",
        "disease_en": "Viral Influenza",
        "specialist_ur": "جنرل فزیشن (General Physician)",
        "urgency": "LOW",
        "key_symptoms": ["بخار", "گلے میں درد", "کھانسی", "تھکاوٹ", "سر درد"],
        "advice_ur": "مکمل آرام کریں، نیم گرم پانی اور جوشاندہ لیں۔ پیراسیٹامول لے سکتے ہیں اگر الرجی نہ ہو۔",
        "red_flags": ["بخار 3 دن سے زیادہ 103F سے اوپر رہے", "کھانسی میں خون آنا"]
    },
    {
        "disease_ur": "گیسٹرو اور معدے کی سوزش (Gastroenteritis / Acid Reflux)",
        "disease_en": "Gastroenteritis / Gastritis",
        "specialist_ur": "ماہر امراض معدہ و جگر (Gastroenterologist)",
        "urgency": "MODERATE",
        "key_symptoms": ["پیٹ میں درد", "الٹی", "متلی", "دست"],
        "advice_ur": "او آر ایس (ORS) کا استعمال زیادہ کریں تاکہ پانی اور نمکیات کی کمی نہ ہو۔ مرغن اور تلی ہوئی غذاؤں سے پرہیز کریں۔",
        "red_flags": ["مسلسل الٹی کی وجہ سے پانی نہ ٹھہرنا", "پاخانے میں خون آنا", "شدید کمزوری"]
    },
    {
        "disease_ur": "مائیگرین یا تناؤ کا سر درد (Migraine / Tension Headache)",
        "disease_en": "Migraine / Tension Headache",
        "specialist_ur": "ماہر امراض اعصاب (Neurologist)",
        "urgency": "LOW",
        "key_symptoms": ["سر درد", "چکر آنا", "متلی"],
        "advice_ur": "تاریک اور پرسکون کمرے میں آرام کریں۔ پانی کی مقدار بڑھائیں اور اسکرین کا استعمال کم کریں۔",
        "red_flags": ["اچانک شدید ترین سر درد", "آنکھوں کے سامنے اندھیرا آنا", "بولنے میں لڑکھڑاہٹ"]
    },
    {
        "disease_ur": "ذیابیطس اور شوگر کے مسائل (Diabetes Complications)",
        "disease_en": "Type 2 Diabetes Mellitus",
        "specialist_ur": "ماہر امراض ذیابیطس (Endocrinologist)",
        "urgency": "MODERATE",
        "key_symptoms": ["ذیابیطس", "تھکاوٹ", "بار بار پیشاب آنا", "چکر آنا"],
        "advice_ur": "فوری طور پر فاسٹنگ اور رینڈم بلڈ شوگر چیک کریں۔ میٹھی اشیاء سے مکمل پرہیز کریں۔",
        "red_flags": ["بلڈ شوگر کا 300 سے بڑھ جانا", "بے ہوشی کے اثرات"]
    }
]


def evaluate_symptoms(symptoms: List[str]) -> Dict[str, Any]:
    """Match symptoms against clinical rules and return diagnosis, severity, and guidance."""
    if not symptoms:
        return {
            "condition_ur": "علامات واضح نہیں ہیں",
            "condition_en": "Insufficient symptoms provided",
            "severity": "UNKNOWN",
            "urgency_level": "Normal",
            "specialist": "جنرل فزیشن (General Physician)",
            "advice": "براہ کرم اپنی تمام علامات تفصیل سے بتائیں تاکہ درست رہنمائی کی جا سکے۔",
            "matched_symptoms": []
        }

    scored_matches = []
    for rule in DISEASE_RULES:
        match_count = sum(1 for sym in symptoms if any(k in sym for k in rule["key_symptoms"]))
        if match_count > 0:
            score = match_count / len(rule["key_symptoms"])
            scored_matches.append((score, match_count, rule))

    if not scored_matches:
        return {
            "condition_ur": "عام صحت کے مسائل (General Health Evaluation)",
            "condition_en": "Non-specific symptoms",
            "severity": "LOW",
            "urgency_level": "Non-Urgent",
            "specialist": "جنرل فزیشن (General Physician)",
            "advice": "آرام کریں اور علامات برقرار رہنے کی صورت میں ڈاکٹر سے معائنہ کروائیں۔",
            "matched_symptoms": symptoms
        }

    # Pick highest scoring rule
    scored_matches.sort(key=lambda x: (x[1], x[0]), reverse=True)
    best_match = scored_matches[0][2]

    return {
        "condition_ur": best_match["disease_ur"],
        "condition_en": best_match["disease_en"],
        "severity": best_match["urgency"],
        "specialist": best_match["specialist_ur"],
        "advice": best_match["advice_ur"],
        "red_flags": best_match["red_flags"],
        "matched_symptoms": symptoms
    }

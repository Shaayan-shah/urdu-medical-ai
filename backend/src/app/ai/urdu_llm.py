"""
Bilingual Urdu & English Clinical Reasoning Consultant
Generates empathetic, accurate, and structured medical advice in fluent Urdu.
"""

from typing import List, Dict, Any
from app.ai.urdu_nlp import extract_symptom_tokens, normalize_urdu_text
from app.ai.symptom_engine import evaluate_symptoms


def generate_urdu_consultation(user_query: str, chat_history: List[Dict[str, str]] = None) -> Dict[str, Any]:
    """Analyze patient query in Urdu/English and generate structured clinical advice."""
    cleaned_query = normalize_urdu_text(user_query)
    symptoms = extract_symptom_tokens(cleaned_query)
    
    # Evaluate triage
    triage = evaluate_symptoms(symptoms)
    
    # Formulate Urdu clinical response
    condition_ur = triage["condition_ur"]
    severity = triage["severity"]
    specialist = triage["specialist"]
    advice = triage["advice"]
    
    # Severity badge styling
    severity_labels = {
        "EMERGENCY": "🚨 فوری ایمرجنسی (Immediate Emergency)",
        "HIGH": "⚠️ شدید علامات (High Priority)",
        "MODERATE": "⚡ درمیانی علامات (Moderate)",
        "LOW": "ℹ️ معمولی علامات (Mild / Routine)"
    }
    
    severity_text = severity_labels.get(severity, "معمول کے مطابق")
    
    response_urdu = f"""
سلام! میں آپ کا اردو میڈیکل اے آئی اسسٹنٹ ہوں۔

🩺 **ممکنہ عارضہ (Probable Assessment)**:
{condition_ur}

📊 **شدت کی سطح (Severity Level)**:
{severity_text}

👨‍⚕️ **متعلقہ ڈاکٹر (Recommended Specialist)**:
{specialist}

💡 **ابتدائی طبی مشورہ (Immediate Care Advice)**:
{advice}

⚠️ **ضروری احتیاط (Clinical Disclaimer)**:
یہ تجزیہ صرف معلوماتی رہنمائی کے لیے ہے۔ حتمی تشخیص اور علاج کے لیے مستند ڈاکٹر سے ذاتی طور پر رجوع فرمائیں۔
""".strip()

    return {
        "response_text": response_urdu,
        "triage_summary": triage,
        "language": "ur",
        "detected_symptoms": symptoms
    }

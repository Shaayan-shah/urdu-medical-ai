"""Medical knowledge base data"""

DISEASES_DATABASE = [
    {
        "id": 1,
        "name": "بخار (Fever)",
        "symptoms": ["حرارت", "کمزوری", "سردی لگنا"],
        "causes": ["وائرل انفیکشن", "بیکٹیریل انفیکشن"],
        "treatment": ["آرام", "دوائی", "سیال لینا"],
        "prevention": ["ہاتھ دھونا", "صفائی"]
    },
    {
        "id": 2,
        "name": "سردی (Cold)",
        "symptoms": ["کھانسی", "چھینکیں", "گلے میں خراش"],
        "causes": ["وائرل انفیکشن"],
        "treatment": ["آرام", "گرم شورباہ", "وٹامن C"],
        "prevention": ["ہاتھ دھونا", "کھانسی کے وقت منہ ڈھانکنا"]
    },
    {
        "id": 3,
        "name": "سر میں درد (Headache)",
        "symptoms": ["سر میں تکلیف", "روشنی سے سنسنی"],
        "causes": ["تناؤ", "نیند کی کمی", "ہائڈریشن کی کمی"],
        "treatment": ["آرام", "دوائی", "پانی پینا"],
        "prevention": ["تناؤ کم کرنا", "مناسب نیند"]
    },
]

MEDICATIONS_DATABASE = [
    {
        "id": 1,
        "name": "Paracetamol",
        "uses": ["بخار", "درد"],
        "side_effects": ["الرجی", "نیند میں خلل"],
        "interactions": [],
    },
    {
        "id": 2,
        "name": "Aspirin",
        "uses": ["درد", "سوجن کم کرنا"],
        "side_effects": ["پیٹ میں خراش", "خونی قے"],
        "interactions": ["Warfarin", "Ibuprofen"],
    },
]

SYMPTOMS_DATABASE = [
    {
        "symptom": "بخار",
        "possible_conditions": ["انفلوئنزا", "ملیریا", "نمونیا"],
        "severity": "medium"
    },
    {
        "symptom": "کھانسی",
        "possible_conditions": ["سردی", "نمونیا", "سل"],
        "severity": "low"
    },
]

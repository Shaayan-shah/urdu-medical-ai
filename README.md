# 🏥 Urdu Medical AI — Comprehensive Clinical Healthcare Suite

An intelligent, bilingual healthcare consultation, symptom triage, and medical AI platform built for Urdu-speaking populations. Supports Nastaliq script, Roman Urdu input processing, clinical triage categorization, and drug interaction analysis.

---

## 🌟 Key Architecture & Capabilities

```
urdu-medical-ai/
├── backend/
│   └── src/app/ai/
│       ├── urdu_nlp.py             # Nastaliq normalization, diacritic stripping, tokenization
│       ├── symptom_engine.py       # Clinical triage categorization mapped to medical specialties
│       ├── urdu_llm.py             # Bilingual structured medical response reasoning engine
│       └── drug_checker.py         # Drug-drug interaction detector & dosage precautions
│
├── standalone_app/
│   └── streamlit_app.py            # Nastaliq-styled interactive clinical dashboard
│
└── frontend/                       # React 18 + Vite + Tailwind CSS web interface
```

---

## 🚀 Core Features

1. **Urdu Clinical NLP**: Seamlessly processes both Nastaliq Urdu (`مجھے تیز بخار اور کھانسی ہے`) and Roman Urdu (`mujhe bukhar aur khansi hai`).
2. **Deterministic Triage & Red-Flag Detection**: Identifies acute medical emergencies (cardiac symptoms, severe dyspnea, neurological red flags) and directs patients to emergency care.
3. **Specialist Recommendation**: Recommends appropriate clinical departments (Cardiology, Pulmonology, Gastroenterology, Neurology, Endocrinology, General Medicine).
4. **Drug Safety & Interaction Checker**: Validates drug combinations (e.g. Aspirin + Brufen gastrointestinal bleeding risks).
5. **Interactive UI**: Clean dark theme with Nastaliq font typography and dual Urdu/English support.

---

## 🛠️ Quick Start

### 1. Install Dependencies
```bash
pip install -r backend/requirements.txt
```

### 2. Launch Interactive Dashboard
```bash
# Windows 1-Click
start.bat

# Or via Command Line:
python -m streamlit run standalone_app/streamlit_app.py
```

---

## ⚠️ Medical Disclaimer
*This platform provides clinical triage and educational information for Urdu-speaking users. It does not replace formal medical diagnosis, physical examinations, or prescriptions from a licensed physician.*

---

## 📜 License
MIT License • Engineered by [Shayan Shah](https://github.com/Shaayan-shah)

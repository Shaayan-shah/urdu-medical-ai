"""
Urdu Medical AI — Interactive Clinical Web Application
Features Nastaliq Urdu RTL interface, symptom analyzer, triage evaluator, and live chat.
"""

import streamlit as st
import sys
from pathlib import Path

# Add backend/src to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend" / "src"))

from app.ai.urdu_nlp import normalize_urdu_text, extract_symptom_tokens
from app.ai.symptom_engine import evaluate_symptoms, DISEASE_RULES
from app.ai.urdu_llm import generate_urdu_consultation
from app.ai.drug_checker import check_drug_safety, DRUG_DATABASE

st.set_page_config(
    page_title="Urdu Medical AI — اردو میڈیکل اے آئی",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Nastaliq CSS styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Nastaliq+Urdu:wght@400;700&display=swap');

.urdu-font {
    font-family: 'Noto Nastaliq Urdu', serif;
    direction: rtl;
    text-align: right;
    line-height: 2.2;
    font-size: 18px;
}

.urdu-header {
    font-family: 'Noto Nastaliq Urdu', serif;
    direction: rtl;
    text-align: right;
    color: #0d9488;
    font-size: 30px;
    font-weight: bold;
}

.triage-card {
    background-color: #0f172a;
    border-radius: 12px;
    padding: 20px;
    border: 1px solid #1e293b;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="urdu-header">🏥 اردو میڈیکل اے آئی — صحت و طب کا ڈیجیٹل معاون</div>', unsafe_allow_html=True)
st.caption("AI-Powered Clinical Consultation, Symptom Triage, and Healthcare Guidance in Fluent Urdu")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["💬 طبی مشورہ (AI Consultation)", "🔍 علامات کی جانچ (Symptom Checker)", "💊 ادویات کی معلومات (Drug Safety)", "📚 طبی انسائیکلوپیڈیا (Medical Encyclopedia)"])

# TAB 1: Chat Consultation
with tab1:
    st.subheader("طبی سوال پوچھیں (Ask a Medical Question)")
    user_input = st.text_area(
        "اپنی علامات یا طبی مسئلہ اردو یا رومن اردو میں لکھیں:",
        placeholder="مثال: مجھے 2 دن سے تیز بخار اور گلے میں شدید درد ہے۔",
        height=100
    )
    
    if st.button("طبی تجزیہ حاصل کریں (Analyze)", type="primary"):
        if user_input.strip():
            with st.spinner("طبی تجزیہ کیا جا رہا ہے..."):
                result = generate_urdu_consultation(user_input)
                
                st.markdown(f'<div class="triage-card urdu-font">{result["response_text"]}</div>', unsafe_allow_html=True)
        else:
            st.warning("براہ کرم سوال درج کریں۔")

# TAB 2: Symptom Checker
with tab2:
    st.subheader("علامات کا انتخاب کریں (Select Symptoms)")
    symptom_options = [
        "سر درد (Headache)", "بخار (Fever)", "کھانسی (Cough)", "سینے میں درد (Chest Pain)",
        "سانس میں دشواری (Shortness of Breath)", "پیٹ میں درد (Stomach Pain)", "الٹی / متلی (Nausea/Vomiting)",
        "دست (Diarrhea)", "جوڑوں کا درد (Joint Pain)", "تھکاوٹ اور کمزوری (Fatigue)", "گلے میں درد (Sore Throat)"
    ]
    
    selected_symptoms = st.multiselect("موجودہ علامات چنیں:", symptom_options)
    
    if st.button("تشخیصی رپورٹ دیکھیں (Check Diagnosis)", type="primary"):
        if selected_symptoms:
            # Map back to urdu tokens
            cleaned_syms = [s.split(" (")[0] for s in selected_symptoms]
            triage_res = evaluate_symptoms(cleaned_syms)
            
            st.success(f"ممکنہ عارضہ: {triage_res['condition_ur']}")
            st.info(f"شدت کی سطح: {triage_res['severity']}")
            st.write(f"**متعلقہ شعبہ:** {triage_res['specialist']}")
            st.write(f"**ہدایات:** {triage_res['advice']}")
            if "red_flags" in triage_res:
                st.warning("**خطرناک علامات جن پر فوری ہسپتال جائیں:**")
                for rf in triage_res["red_flags"]:
                    st.write(f"- {rf}")
        else:
            st.warning("کم از کم ایک علامت کا انتخاب کریں۔")

# TAB 3: Drug Safety
with tab3:
    st.subheader("دوائیوں کی حفاظت اور موازنہ (Medicine Safety & Interactions)")
    drug_list = list(DRUG_DATABASE.keys())
    selected_drugs = st.multiselect("دوائیں منتخب کریں:", drug_list, format_func=lambda x: DRUG_DATABASE[x]["name_ur"])
    
    if st.button("سیفٹی چیک کریں (Verify Safety)", type="primary"):
        if selected_drugs:
            safety_res = check_drug_safety(selected_drugs)
            if safety_res["warnings"]:
                for w in safety_res["warnings"]:
                    st.error(w)
            else:
                st.success("✅ منتخب ادویات کے درمیان کوئی شدید تعامل (Interaction) نہیں پایا گیا۔")
                
            for med in safety_res["medications"]:
                with st.expander(med["name_ur"]):
                    st.write(f"**استعمال:** {med['uses_ur']}")
                    st.write(f"**خوراک کی حد:** {med['max_dose_ur']}")
                    st.write(f"**پرہیز:** {med['contraindications_ur']}")

# TAB 4: Encyclopedia
with tab4:
    st.subheader("طبی انسائیکلوپیڈیا (Medical Encyclopedia)")
    for rule in DISEASE_RULES:
        with st.expander(rule["disease_ur"]):
            st.write(f"**English Name:** {rule['disease_en']}")
            st.write(f"**Severity Category:** {rule['urgency']}")
            st.write(f"**Specialist:** {rule['specialist_ur']}")
            st.write(f"**Care Guidance:** {rule['advice_ur']}")

st.divider()
st.caption("Urdu Medical AI v2.0 • Created by Shayan Shah • Disclaimer: Not a substitute for licensed medical practitioners.")

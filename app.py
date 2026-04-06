import streamlit as st
from src.predictor import analyze

st.set_page_config(page_title="Pharma AI Assistant", layout="centered")

# Title
st.title("💊 Pharma AI Assistant")
st.markdown("AI-powered tool for clinical insights and drug safety")

# Disclaimer
st.warning("⚠️ This is an AI assistant and not a medical professional.")

# Input section
st.subheader("🧾 Enter Patient Details")

symptoms = st.text_area("Symptoms (e.g., fever, cough, headache)")
drugs = st.text_input("Drugs (comma separated)")

# Button
if st.button("Analyze"):
    if not symptoms.strip():
        st.warning("Please enter symptoms")
    else:
        # Rule-based analysis
        diagnosis, interactions = analyze(symptoms, drugs)

        # Diagnosis (rule-based)
        st.subheader("📊 Possible Diagnosis")
        for d in diagnosis:
            st.write(f"- {d}")

        # Drug interactions
        if drugs:
            st.subheader("⚠️ Drug Safety Check")
            for w in interactions:
                if "High" in w:
                    st.error(w)
                elif "Medium" in w:
                    st.warning(w)
                else:
                    st.success(w)
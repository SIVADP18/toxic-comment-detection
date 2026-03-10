import streamlit as st

from src.preprocess import clean_text
from src.toxicity_detector import predict_toxicity
from src.language_detector import detect_language


st.set_page_config(page_title="Toxic Comment Detector", layout="centered")

st.title("🛡️ Social Media Toxic Comment Detection")
st.caption("Handles spelling mistakes, disguised words, number tricks and repeated letters")

st.divider()

comment = st.text_area("💬 Enter Comment", height=150)

analyze = st.button("🔍 Analyze Comment")

if analyze:

    if comment.strip() == "":
        st.warning("⚠ Please enter a comment")
        st.stop()

    if len(comment.strip()) < 2:
        st.warning("⚠ Comment too short to analyze")
        st.stop()

    language = detect_language(comment)

    cleaned = clean_text(comment)

    label, score = predict_toxicity(cleaned)

    st.divider()
    st.subheader("📊 Analysis Result")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Detected Language:**", language)
        st.write("**Processed Text:**", cleaned)

    with col2:

        if score > 0.75:
            st.error("🚨 Highly Toxic Comment")

        elif score > 0.4:
            st.warning("⚠ Possibly Toxic")

        else:
            st.success("✅ Non-Toxic Comment")

    st.write("### Toxicity Meter")

    st.progress(float(score))

    st.write("Toxicity Score:", round(score, 2))
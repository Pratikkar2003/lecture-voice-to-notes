import streamlit as st
from src.wav_to_text_pdf import convert_wav_to_text_pdf

# Page config
st.set_page_config(page_title="Lecture Voice-to-Notes", page_icon="🎧", layout="centered")

# --- Custom CSS for card style ---
st.markdown("""
    <style>
    /* Center the card */
    .card {
        background: white;
        padding: 30px;
        width: 400px;
        border-radius: 12px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        text-align: center;
        margin: auto;
    }

    h2 {
        color: #e53935;
        margin-bottom: 10px;
    }

    p {
        font-size: 14px;
        color: #555;
    }

    div.stButton > button {
        width: 100%;
        padding: 12px;
        border: none;
        background: #e53935;
        color: white;
        font-size: 15px;
        border-radius: 8px;
        cursor: pointer;
    }

    div.stButton > button:hover {
        background: #d32f2f;
    }

    footer {
        margin-top: 15px;
        font-size: 12px;
        color: #777;
    }
    </style>
""", unsafe_allow_html=True)

# --- Card layout ---
st.markdown('<div class="card">', unsafe_allow_html=True)

st.markdown("<h2>Lecture Voice-to-Notes</h2>", unsafe_allow_html=True)
st.markdown("<p>Upload WAV lecture audio to generate PDF notes</p>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("", type=["wav"])

if uploaded_file is not None:
    if st.button("Convert & Download PDF"):
        with st.spinner("Converting audio to text..."):
            try:
                text, pdf_path = convert_wav_to_text_pdf(uploaded_file)
            except Exception as e:
                st.error(f"Error: {e}")
            else:
                st.success("✅ Conversion completed!")

                # Display extracted text
                st.text_area("📝 Extracted Text", text, height=200)

                # Download PDF
                with open(pdf_path, "rb") as f:
                    st.download_button(
                        "📄 Download PDF",
                        f,
                        file_name="lecture_notes.pdf",
                        mime="application/pdf"
                    )

st.markdown("<footer>WAV format only • Speech-to-Text AI</footer>", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

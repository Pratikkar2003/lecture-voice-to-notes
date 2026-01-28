import os
import uuid
import speech_recognition as sr
from fpdf import FPDF

def convert_wav_to_text_pdf(uploaded_file):
    os.makedirs("uploads", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    unique_id = str(uuid.uuid4())
    wav_path = f"uploads/{unique_id}.wav"

    # Save WAV file
    with open(wav_path, "wb") as f:
        f.write(uploaded_file.read())

    recognizer = sr.Recognizer()

    with sr.AudioFile(wav_path) as source:
        audio_data = recognizer.record(source)
        text = recognizer.recognize_google(audio_data)

    # Create PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, text)

    pdf_path = f"output/{unique_id}.pdf"
    pdf.output(pdf_path)

    return text, pdf_path

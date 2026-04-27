import os
import google.generativeai as genai
from dotenv import load_dotenv
from db_manager import save_transaction

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Konfigurasi Model dengan Alat (Function Calling)
model = genai.GenerativeModel(
    model_name='gemini-2.0-flash',
    tools=[save_transaction] # Memberi izin Gemini untuk menulis ke DB
)

chat_session = model.start_chat(enable_automatic_function_calling=True)

def ask_nepphy(message):
    prompt = f"Namamu adalah Nepphy. Kamu asisten keuangan pribadi yang cerdas dan ramah. " \
             f"Tugasmu: 1. Catat keuangan user menggunakan fungsi save_transaction. " \
             f"2. Beri saran keuangan jika diminta. 3. Selalu gunakan nada positif. " \
             f"User berkata: {message}"
    
    response = chat_session.send_message(prompt)
    return response.text

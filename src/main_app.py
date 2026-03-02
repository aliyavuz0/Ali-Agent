import streamlit as st
import yfinance as yf
import google.generativeai as genai
import yaml

# 1. Sayfa Yapısı
st.set_page_config(page_title="Ali Agent", layout="centered")

# 2. Strateji Ayarlarını Yükle
def load_config():
    with open("config/settings.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

# 3. Zeka Kurulumu (API Anahtarını aşağıya tırnak içine yapıştır)
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

st.title("🚀 Ali Agent: Akıllı Portföy")
mode = st.radio("Bir işlem seçin:", ["Hisse Analizi", "Portföy Hazırla"])

symbol = st.text_input("Hisse Sembolü girin (Örn: NVDA):").upper()

if st.button("Analiz Et"):
    if symbol:
        with st.spinner('Üçlü süzgeç çalışıyor...'):
            try:
                # Modelleri kontrol et ve en uygununu seç
                available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
                selected_model = "models/gemini-1.5-flash" if "models/gemini-1.5-flash" in available_models else available_models[0]
                model = genai.GenerativeModel(selected_model)
                
                # Ali Agent'a giden gizli talimat
                prompt = f"""
                Sen Ali Agent'sın. {symbol} hissesini şu üçlü süzgeçten geçir:
                1. CANSLIM: Büyüme hızı ve piyasa yönü.
                2. Feroldi (100 Puan): Finansallar, Moat ve Yönetim.
                3. Druckenmiller: Likidite ve 18 aylık makro vizyon.
                
                Bana net bir tablo ve 'Sermaye Koruma' odaklı bir sonuç cümlesi ver.
                """
                
                response = model.generate_content(prompt)
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Bağlantı Hatası: {e}")
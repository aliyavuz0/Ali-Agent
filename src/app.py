import yfinance as ticker_data
import yaml
import google.generativeai as ai_model

# 1. Ayarları ve Stratejiyi Yükle [cite: 70, 116]
def load_strategy():
    with open("config/settings.yaml", "r", encoding="utf-8") as file:
        return yaml.safe_load(file)

# 2. Piyasa Verilerini Çek (CANSLIM ve Finansallar için) [cite: 11, 119]
def get_market_data(symbol):
    stock = ticker_data.Ticker(symbol)
    info = stock.info
    # Basit finansal verileri alalım
    return {
        "price": info.get("currentPrice"),
        "revenue_growth": info.get("revenueGrowth"),
        "profit_margins": info.get("profitMargins"),
        "debt_to_equity": info.get("debtToEquity"),
        "insider_pct": info.get("heldPercentInsiders")
    }

# 3. Ali Agent Analiz Motoru [cite: 125, 127]
def run_ali_agent_analysis(symbol):
    strategy = load_strategy()
    data = get_market_data(symbol)
    
    # Gemini'ye gönderilecek talimat [cite: 129]
    prompt = f"""
    Sen Ali Agent'sın. Elimdeki şu verileri kullanarak {symbol} hissesini analiz et:
    Veriler: {data}
    
    Analiz Süreci:
    1. CANSLIM Filtresi: Büyüme ivmesi nasıl?
    2. Feroldi 100 Puan: Finansal sağlamlık, Hendek ve Yönetim kalitesi [cite: 70-71].
    3. Druckenmiller Bakışı: Likidite ve sermaye koruma açısından '18 aylık projeksiyon' ne diyor? [cite: 148, 158]
    
    Bana puanlanmış bir rapor ve net bir 'Al/Sat/Bekle' kararı ver.
    """
    
    # Burada Gemini API devreye giriyor
    # Not: API anahtarın Antigravity ortamında tanımlı olmalıdır.
    model = ai_model.GenerativeModel("gemini-1.5-pro")
    response = model.generate_content(prompt)
    return response.text

# Test Çalıştırması
# print(run_ali_agent_analysis("NVDA"))
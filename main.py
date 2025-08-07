# 🔬 Radyasyon Simülasyonu Başlangıç Dosyası
# 📌 Bu simülasyon Mars koşullarında Dsup ve melanin temelli korumaları test eder.
# 📚 Kaynaklar: Hashimoto et al. (2016), Dadachova et al. (2007), NASA Veggie Project, ESA Mission Reports

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Radyasyon Simülasyonu",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 🌌 Başlık ve Giriş
st.title("☢️ Uzay Ortamında Radyasyon Koruma Simülasyonu")
st.markdown("""
Bu simülasyon, Mars ortamında radyasyonun etkilerini azaltmak için Dsup proteini, melanin, jel koruma katmanları ve uzay kapsül içi yapıların etkisini analiz eder.

### 🔬 Kullanılan Modüller:
- **Dsup ve Melanin Bazlı Koruma**
- **Bitki Kök Jel Koruması**
- **Uzay Kapsülü ve Sera Jel Kombinasyonları**
- **AI Destekli Yorumlama**
- **Bitki Ürün Kalitesi Tahmini**
- **Görev Senaryosu Bazlı Radyasyon Maruziyeti (ISS, Ay, Mars)**

> 🔎 Tüm veriler bilimsel kaynaklara dayanmaktadır. Detaylı kaynakça grafiklerin altında yer alır.""")
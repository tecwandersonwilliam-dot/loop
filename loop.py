import streamlit as st
import math
import urllib.parse
from datetime import datetime
import pytz

# Configuração da Página
st.set_page_config(page_title="Instrumentação Pro", page_icon="📟", layout="centered")

# --- LÓGICA DE RESET ---
def reiniciar():
    for key in st.session_state.keys():
        del st.session_state[key]
    st.rerun()

# Estilização Mobile
st.markdown("""
    <style>
    .stNumberInput input { font-size: 1.5rem !important; }
    div[data-testid="stMetricValue"] { font-size: 1.8rem !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("📟 Instrumentação Pro")
st.caption("Engenharia Wanderson William")

# --- IDENTIFICAÇÃO E RESPONSABILIDADE ---
with st.expander("🔍 Identificação e Responsabilidade", expanded=True):
    tag = st.text_input("TAG do Instrumento", value="PT-101", key="tag").upper()
    equipamento = st.text_input("Equipamento / Localização", value="Tanque de Condensado", key="equip")
    
    col_mod, col_sn = st.columns(2)
    modelo = col_mod.text_input("Modelo", value="Rosemount 3051", key="modelo")
    n_serie = col_sn.text_input("Nº de Série", value="SN-123456", key="serie")
    
    art_trt = st.text_input("Nº da ART / TRT", value="0000000000", key="art")

# --- CONFIGURAÇÃO TÉCNICA ---
with st.expander("⚙️ Parâmetros de Range", expanded=False):
    col_un, col_range = st.columns([1, 1])
    unidade = col_un.selectbox("Unidade", ["Bar", "°C", "m³", "%", "mm", "mmH2O", "L/h", "kg/h"], key="unid")
    
    col_lrv, col_urv = st.columns(2)
    lrv = col_lrv.number_input("LRV (4mA)", value=0.0, key="lrv")
    urv = col_urv.number_input("URV (20mA)", value=10.0, key="urv")

# --- LEITURA DE CAMPO ---
st.subheader("📥 Leitura de Sinal")
ma_lido = st.number_input("Corrente lida (mA)", min_value=0.0, max_value=22.0, value=4.0, step=0.001, format="%.3f", key="ma")

# --- CÁLCULOS ---
# Se mA for menor que 4, o cálculo ainda segue a reta para mostrar sub-escala
porcentagem = ((ma_lido - 4) / 16) * 100
valor_eng = ((ma_lido - 4) / 16) * (urv - lrv) + lrv

# --- RESULTADOS ---
st.markdown("---")
c1, c2 = st.columns(2)
c1.metric(f"Valor em {unidade}", f"{valor_eng:.2f}")
c2.metric("Span / Abertura", f"{porcentagem:.1f}%")

# --- BOTÕES DE AÇÃO ---
st.markdown("---")

# Data e Hora para o relatório
fuso = pytz.timezone('America/Sao_Paulo')
data_hora = datetime.now(fuso).strftime("%d/%m/%Y às %H:%M:%S")

texto_whatsapp = (
    f"*CHECKLIST DE INSTRUMENTAÇÃO*\n"
    f"📅 {data_hora}\n\n"
    f"🏷️ *TAG:* {tag}\n"
    f"🏗️ *Equipamento:* {equipamento}\n"
    f"📦 *Modelo:* {modelo} | *Série:* {n_serie}\n"
    f"📏 *Range:* {lrv} a {urv} {unidade}\n"
    f"----------------------------\n"
    f"📥 *Entrada:* {ma_lido:.3f} mA\n"
    f"📤 *Saída:* {valor_eng:.2f} {unidade}\n"
    f"📊 *Porcentagem:* {porcentagem:.1f}%\n"
    f"----------------------------\n"
    f"👷 *Resp. Técnico:* Wanderson William\n"
    f"📜 *ART/TRT:* {art_trt}\n\n"
    f"© Engenharia de Manutenção"
)

link_wa = f"https://wa.me/?text={urllib.parse.quote(texto_whatsapp)}"

# Colunas para os botões de Enviar e Resetar
col_btn1, col_btn2 = st.columns([2, 1])

with col_btn1:
    st.markdown(f'''
        <a href="{link_wa}" target="_blank">
            <button style="width:100%; background-color:#25D366; color:white; border:none; padding:12px; border-radius:8px; font-weight:bold; cursor:pointer;">
                📲 ENVIAR WHATSAPP
            </button>
        </a>
    ''', unsafe_allow_html=True)

with col_btn2:
    if st.button("🔄 RESET"):
        reiniciar()

st.caption("© 2025 | Wanderson William")
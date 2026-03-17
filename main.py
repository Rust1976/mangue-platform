import streamlit as st
import pandas as pd
import numpy as np
import pydeck as pdk

# Configuração de Identidade Visual (Sexy Canvas - Dark Mode)
st.set_page_config(page_title="Mangue Carbon Ecosystem", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #06090f; color: #e6edf3; }
    .stMetric { background-color: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 15px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🌱 Ecossistema Mangue Carbon")
st.write("Inteligência Geoespacial e Bioeconomia Integrada")

# Navegação entre as ABAS
aba = st.sidebar.selectbox("Selecione a Camada de Dados:", ["Dashboard Geral", "Aba Solo (Piaçaguera)", "Aba Água (Mantiqueira)", "Aba Ar (Carbono)"])

if aba == "Dashboard Geral":
    col1, col2, col3 = st.columns(3)
    col1.metric("Área Sob Gestão", "1.120 Hectares", "Piaçaguera")
    col2.metric("Rating de Resiliência", "AA+", "Mantiqueira")
    col3.metric("Status do Ecossistema", "Ativo", "Real-time")
    
    st.subheader("Visualização de Satélite - Ativos Críticos")
    # Coordenadas de Piaçaguera
    view_state = pdk.ViewState(latitude=-23.88, longitude=-46.33, zoom=12, pitch=45)
    layer = pdk.Layer('ScatterplotLayer', data=pd.DataFrame({'lat': [-23.88], 'lon': [-46.33]}), get_position='[lon, lat]', get_color='[0, 255, 0, 160]', get_radius=1000)
    st.pydeck_chart(pdk.Deck(map_style='mapbox://styles/mapbox/dark-v10', initial_view_state=view_state, layers=[layer]))

elif aba == "Aba Solo (Piaçaguera)":
    st.header("🧪 Aba Solo - Auditoria de Biomassa")
    st.info("Monitoramento de Blue Carbon e sedimentos em manguezal.")
    st.line_chart(np.random.randn(20, 2)) # Simulação de dados de biomassa

elif aba == "Aba Água (Mantiqueira)":
    st.header("💧 Aba Água - Segurança Hídrica")
    st.info("Monitoramento de vazão e recarga hídrica na Serra da Mantiqueira.")
    st.bar_chart(np.random.randn(30, 1))

elif aba == "Aba Ar (Carbono)":
    st.header("🌬️ Aba Ar - Créditos de Alta Integridade")
    st.info("Sequestro de CO2 e rastreabilidade de emissões.")
    st.area_chart(np.random.randn(20, 1))

import streamlit as st

# --------------------------------
# CABEÇALHO - CAOA LOGÍSTICA
# --------------------------------
st.set_page_config(
    page_title="Central de Ferramentas Logística",
    page_icon="🚛",
    layout="wide"
)

col_esquerda, col_centro, col_direita = st.columns([1, 2, 1])

with col_centro:

    st.image(
        "logo_logistica.webp",
        width=260
    )

    st.markdown("""
        <h1 style="
            text-align: center;
            color: #201B50;
            font-size: 30px;
            font-weight: 800;
            margin-top: -15px;
            margin-bottom: 5px;
        ">
            CENTRAL DE FERRAMENTAS
        </h1>

        <h2 style="
            text-align: center;
            color: #62C49A;
            font-size: 23px;
            font-weight: 700;
            margin-top: 0px;
        ">
            LOGÍSTICA
        </h2>

        <p style="
            text-align: center;
            color: #64748b;
            font-size: 14px;
        ">
            Portal de acesso a sistemas e ferramentas logísticas
        </p>
    """, unsafe_allow_html=True)

st.divider()

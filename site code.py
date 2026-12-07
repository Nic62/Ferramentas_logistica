import streamlit as st

# ==========================================
# CONFIGURAÇÕES
# ==========================================

st.set_page_config(
    page_title="Central de Ferramentas Logística",
    page_icon="Logotipo.webp",
    layout="wide"
)

# ==========================================
# ESTILO
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F4F6FA;
}

.titulo {
    color: #111111;
    font-size: 44px;
    font-weight: 900;
    text-align: center;
}

.subtitulo {
    color: #111111;
    font-size: 34px;
    font-weight: 900;
    text-align: center;
}

.descricao {
    color: #222222;
    font-size: 17px;
    font-weight: 600;
    text-align: center;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #B8BEC9;
    border-radius: 14px;
}

div[data-testid="stVerticalBlockBorderWrapper"] h1,
div[data-testid="stVerticalBlockBorderWrapper"] h2,
div[data-testid="stVerticalBlockBorderWrapper"] h3,
div[data-testid="stVerticalBlockBorderWrapper"] h4 {
    color: #000000;
}

div.stLinkButton > a {
    background-color: #201B50 !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# LOGO
# ==========================================

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.image("Logotipo.webp", width=380)

# ==========================================
# CABEÇALHO
# ==========================================

st.markdown(
    '<p class="titulo">CENTRAL DE FERRAMENTAS</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitulo">LOGÍSTICA</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="descricao">Portal de acesso rápido aos sistemas e ferramentas da logística</p>',
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# FERRAMENTAS
# ==========================================

ferramentas = [
    {
        "nome": "Central Poka Yoke",
        "categoria": "TODOS",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/auth/poka-yoke/app/index.cfm"
    },
    {
        "nome": "Solicitação Peças",
        "categoria": "TODOS",
        "url": "http://172.16.33.177:8501/cf/auth/home/login/chamada_ativa/solicitacao1/index.cfm"
    },
    {
        "nome": "BI Logística",
        "categoria": "TODOS",
        "url": "https://app.powerbi.com/view?r=eyJrIjoiYjJkMDhmZWItZWM0NC00MTMzLTkwZjAtNjdiMGNlMjRhOWU3IiwidCI6IjE2OTE1YmY1LTg2YmUtNDM1YS04NDhmLWNlMDJjNjA4NzliMyJ9"
    },
    {
        "nome": "Usuário Poka Yoke",
        "categoria": "PRÉDIO WH180",
        "url": "http://172.16.33.177:8500/cf/auth/poka-yoke-180/index.cfm"
    },
    {
        "nome": "Poka Yoke 01/11",
        "categoria": "PRÉDIO WH01/WH10",
        "url": "http://172.16.33.177:8500/cf/auth/poka-yoke/app/index.cfm"
    },
    {
        "nome": "Etiquetas Sub",
        "categoria": "PRÉDIO WH180",
        "url": "http://cf3.caoamontadora.com.br:8501/cf/auth/home/login/70_cold3/"
    },
    {
        "nome": "Banco de Dados",
        "categoria": "TODOS",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/auth/home/login/101/index.cfm"
    },
    {
        "nome": "Chamados",
        "categoria": "TODOS",
        "url": "https://start.caoatec.com.br/sp?id=index"
    },
    {
        "nome": "CAOA Parts",
        "categoria": "TODOS",
        "url": "https://apps.powerapps.com/"
    }
]

# ==========================================
# PESQUISA E FILTRO
# ==========================================

col_pesquisa, col_categoria = st.columns([2, 1])

with col_pesquisa:
    pesquisa = st.text_input(
        "Pesquisar ferramenta",
        placeholder="Digite o nome da ferramenta..."
    )

with col_categoria:

    categorias = [
        "TODOS",
        "PRÉDIO WH01",
        "PRÉDIO WH04",
        "PRÉDIO WH01/WH10",
        "PRÉDIO WH180"
    ]

    categoria_selecionada = st.selectbox(
        "🏢 Selecione o prédio",
        categorias
    )

# ==========================================
# MAPA DE FILTRO
# ==========================================

mapa_predios = {
    "TODOS": [
        "TODOS",
        "PRÉDIO WH01",
        "PRÉDIO WH04",
        "PRÉDIO WH01/WH10",
        "PRÉDIO WH180"
    ],
    "PRÉDIO WH01": [
        "TODOS",
        "PRÉDIO WH01",
        "PRÉDIO WH01/WH10"
    ],
    "PRÉDIO WH04": [
        "TODOS",
        "PRÉDIO WH04"
    ],
    "PRÉDIO WH01/WH10": [
        "TODOS",
        "PRÉDIO WH01/WH10"
    ],
    "PRÉDIO WH180": [
        "TODOS",
        "PRÉDIO WH180"
    ]
}

# ==========================================
# FILTRAGEM
# ==========================================

ferramentas_filtradas = [
    f for f in ferramentas
    if pesquisa.lower() in f["nome"].lower()
    and f["categoria"] in mapa_predios[categoria_selecionada]
]

ferramentas_filtradas.sort(key=lambda x: x["nome"])

# ==========================================
# EXIBIÇÃO
# ==========================================

st.subheader("Ferramentas disponíveis")

st.caption(
    f"{len(ferramentas_filtradas)} ferramenta(s) encontrada(s)"
)

if ferramentas_filtradas:

    colunas = st.columns(3)

    for i, ferramenta in enumerate(ferramentas_filtradas):

        with colunas[i % 3]:

            with st.container(border=True):

                st.subheader(ferramenta["nome"])

                st.caption(
                    f"Categoria: {ferramenta['categoria']}"
                )

                st.link_button(
                    "Acessar ferramenta",
                    ferramenta["url"],
                    use_container_width=True
                )

else:
    st.warning("Nenhuma ferramenta encontrada.")

st.divider()

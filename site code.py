
from pathlib import Path
import streamlit as st

# ==========================================
# CONFIGURAÇÕES
# ==========================================M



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

/* TÍTULOS */
.titulo {
    color: #111111 !important;
    font-size: 44px !important;
    font-weight: 900 !important;
    text-align: center;
}

.subtitulo {
    color: #111111 !important;
    font-size: 34px !important;
    font-weight: 900 !important;
    text-align: center;
}

.descricao {
    color: #222222 !important;
    font-size: 17px !important;
    font-weight: 600 !important;
    text-align: center;
}

/* CARTÕES */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF !important;
    border: 1px solid #B8BEC9 !important;
    border-radius: 14px !important;
}


/* TÍTULOS DOS SISTEMAS - PRETO FORÇADO */
div[data-testid="stVerticalBlockBorderWrapper"] h1,
div[data-testid="stVerticalBlockBorderWrapper"] h2,
div[data-testid="stVerticalBlockBorderWrapper"] h3,
div[data-testid="stVerticalBlockBorderWrapper"] h4,
div[data-testid="stVerticalBlockBorderWrapper"] [data-testid="stMarkdownContainer"] p {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
    font-weight: 900 !important;
    text-shadow: none !important;
}

/* CATEGORIAS */
div[data-testid="stCaptionContainer"] p {
    color: #333333 !important;
    -webkit-text-fill-color: #333333 !important;
    opacity: 1 !important;
}

/* BOTÕES */
div.stLinkButton > a,
div.stLinkButton > a p,
div.stLinkButton > a span {
    background-color: #201B50 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
    font-weight: 400 !important;
}


div.stLinkButton > a p,
div.stLinkButton > a span {
    color: #FFFFFF !important;
    opacity: 1 !important;
    font-weight: 400 !important;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# LOGO
# ==========================================

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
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
# LISTA DE SISTEMAS
# ==========================================

ferramentas = [
    {"nome":"Central Poka Yoke","categoria":"TODOS","url":"http://cf3.caoamontadora.com.br:8500/cf/auth/poka-yoke/app/index.cfm"},
    {"nome":"Solicitação Peças","categoria":"TODOS","url":"http://172.16.33.177:8501/cf/auth/home/login/chamada_ativa/solicitacao1/index.cfm"},
    {"nome":"BI Logística","categoria":"TODOS","url":"https://app.powerbi.com/view?r=eyJrIjoiYjJkMDhmZWItZWM0NC00MTMzLTkwZjAtNjdiMGNlMjRhOWU3IiwidCI6IjE2OTE1YmY1LTg2YmUtNDM1YS04NDhmLWNlMDJjNjA4NzliMyJ9"},
    {"nome":"Usuário Poka Yoke","categoria":"PRÉDIO WH180","url":"http://172.16.33.177:8500/cf/auth/poka-yoke-180/index.cfm"},
    {"nome":"Poka Yoke 01/11","categoria":"PRÉDIO WH01/WH10","url":"http://172.16.33.177:8500/cf/auth/poka-yoke/app/index.cfm"},
    {"nome":"Etiquetas Sub","categoria":"PRÉDIO WH180","url":"http://cf3.caoamontadora.com.br:8501/cf/auth/home/login/70_cold3/"},
    {"nome":"Banco de Dados","categoria":"TODOS","url":"http://cf3.caoamontadora.com.br:8500/cf/auth/home/login/101/index.cfm"},
    {"nome":"Chamados","categoria":"TODOS","url":"https://start.caoatec.com.br/sp?id=index"},
    {"nome":"CAOA Parts","categoria":"TODOS","url":"https://apps.powerapps.com/play/e/default-16915bf5-86be-435a-848f-ce02c60879b3/a/31215daf-6886-4a8c-a982-452eee6eb654"},
    {"nome":"PBS","categoria":"TODOS","url":"http://cf3.caoamontadora.com.br:8500/cf/monitor/PBS/index.cfm?modo=hist"},
    {"nome":"Veículo por Estação","categoria":"TODOS","url":"http://cf3.caoamontadora.com.br:8500/cf/monitor/PBS/pbs_estacao.cfm"},
    {"nome":"Etiquetas Small","categoria":"PRÉDIO WH04","url":"http://cf3.caoamontadora.com.br:8500/cf/auth/home/login/etiqSmall/index.cfm"},
    {"nome":"Painel Poka Yoke","categoria":"PRÉDIO WH01/WH10","url":"http://cf3.caoamontadora.com.br:8500/cf/auth/poka-yoke-180/login.cfm"},
    {"nome":"Monitor WH01","categoria":"PRÉDIO WH01","url":"http://cf3.caoamontadora.com.br:8500/cf/auth/poka-yoke/validar.cfm"},
    {"nome":"Transferência WH01","categoria":"PRÉDIO WH01","url":"http://172.16.33.177:8501/cf/auth/poka-yoke/app/index.cfm"},
    {"nome":"Transferência WH180","categoria":"PRÉDIO WH180","url":"http://172.16.33.177:8500/cf/auth/poka-yoke/app/index.cfm"},
    {"nome":"Mudança de Engenharia","categoria":"TODOS","url":"https://apps.powerapps.com/play/e/default-16915bf5-86be-435a-848f-ce02c60879b3/a/3a7cab6f-43cc-43b3-9882-7901f562f87f?hidenavbar=true"},
    {"nome":"Alterações APP","categoria":"TODOS","url":"http://cf3.caoamontadora.com.br:8500/cf/auth/monitor/chamados_logistica2/catalogo.cfm"},
    {"nome":"D12 FAST","categoria":"PRÉDIO WH01","url":"http://cf3.caoamontadora.com.br:8500/cf/auth/monitor/D12/index.cfm"},
    {"nome":"Formulário Envio","categoria":"TODOS","url":"https://app.produttivo.com.br/works"}
]


# ==========================================
# PESQUISA E FILTROS
# ==========================================

col_pesquisa, col_categoria = st.columns([2, 1])

with col_pesquisa:
    pesquisa = st.text_input(
        "Pesquisar ferramenta",
        placeholder="Digite o nome do sistema..."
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
# FILTRAGEM
# ==========================================

ferramentas_filtradas = []

for ferramenta in ferramentas:

    nome_bate = pesquisa.lower() in ferramenta["nome"].lower()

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

ferramentas_filtradas = [
    f for f in ferramentas
    if pesquisa.lower() in f["nome"].lower()
    and f["categoria"] in mapa_predios[categoria_selecionada]
]
    if nome_bate and categoria_bate:
        ferramentas_filtradas.append(ferramenta)

# ==========================================
# EXIBIÇÃO DOS CARTÕES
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


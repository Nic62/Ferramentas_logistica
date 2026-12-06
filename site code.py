
import streamlit as st

st.set_page_config(
    page_title="Central de Ferramentas Logística",
    page_icon="🚛",
    layout="wide"
)

# ESTILO VISUAL
st.markdown("""
<style>
.stApp {
    background-color: #F4F6FA;
}

/* TÍTULO PRINCIPAL */
.titulo {
    color: #111111 !important;
    font-size: 44px !important;
    font-weight: 900 !important;
    text-align: center;
    margin-bottom: 0;
}

.subtitulo {
    color: #111111 !important;
    font-size: 34px !important;
    font-weight: 900 !important;
    text-align: center;
    margin-top: 0;
}

.descricao {
    color: #222222 !important;
    font-size: 17px !important;
    font-weight: 600 !important;
    text-align: center;
    margin-bottom: 25px;
}

/* TEXTOS DOS CARDS */
div[data-testid="stVerticalBlockBorderWrapper"] h2,
div[data-testid="stVerticalBlockBorderWrapper"] h3 {
    color: #111111 !important;
    font-weight: 800 !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] p {
    color: #222222 !important;
    font-size: 15px !important;
}

/* CARDS */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #D1D5DB;
}

/* BOTÕES - TEXTO NO TAMANHO NORMAL */
div.stLinkButton > a {
    background-color: #201B50;
    color: #FFFFFF !important;
    font-size: 14px !important;
    font-weight: 400 !important;
    border-radius: 8px;
}

div.stLinkButton > a p {
    color: #FFFFFF !important;
    font-size: 14px !important;
    font-weight: 400 !important;
}

div[data-testid="stCaptionContainer"] {
    color: #333333 !important;
}
</style>
""", unsafe_allow_html=True)


# LOGO
col1, col2, col3 = st.columns([1, 2, 1])

#with col2:
   # st.image("logo.png", width=260)


# CABEÇALHO
st.markdown(
    '<p class="titulo">CENTRAL DE FERRAMENTAS</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitulo">LOGÍSTICA</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="descricao">Portal de acesso rápido às ferramentas utilizadas pela logística</p>',
    unsafe_allow_html=True
)

st.divider()


# FERRAMENTAS
ferramentas = [
    {
        "nome": "Instagram",
        "descricao": "Acesse a rede social Instagram.",
        "categoria": "Redes Sociais",
        "url": "https://www.instagram.com/"
    },
    {
        "nome": "LinkedIn",
        "descricao": "Acesse a rede profissional LinkedIn.",
        "categoria": "Redes Sociais",
        "url": "https://www.linkedin.com/"
    },
    {
        "nome": "YouTube",
        "descricao": "Acesse vídeos e conteúdos no YouTube.",
        "categoria": "Redes Sociais",
        "url": "https://www.youtube.com/"
    },
    {
        "nome": "Facebook",
        "descricao": "Acesse a rede social Facebook.",
        "categoria": "Redes Sociais",
        "url": "https://www.facebook.com/"
    },
    {
        "nome": "WhatsApp",
        "descricao": "Acesse o WhatsApp Web.",
        "categoria": "Comunicação",
        "url": "https://web.whatsapp.com/"
    },
    {
        "nome": "TikTok",
        "descricao": "Acesse a rede social TikTok.",
        "categoria": "Redes Sociais",
        "url": "https://www.tiktok.com/"
    }
]


# PESQUISA E FILTRO
col_pesquisa, col_categoria = st.columns([2, 1])

with col_pesquisa:
    pesquisa = st.text_input(
        "Pesquisar ferramenta",
        placeholder="Digite o nome da ferramenta..."
    )

with col_categoria:
    categoria = st.selectbox(
        "Categoria",
        ["Todas", "Redes Sociais", "Comunicação"]
    )


# FILTRAGEM
ferramentas_filtradas = []

for ferramenta in ferramentas:
    nome_bate = pesquisa.lower() in ferramenta["nome"].lower()
    categoria_bate = (
        categoria == "Todas"
        or ferramenta["categoria"] == categoria
    )

    if nome_bate and categoria_bate:
        ferramentas_filtradas.append(ferramenta)


# EXIBIÇÃO DOS CARDS
st.subheader("Ferramentas disponíveis")

if ferramentas_filtradas:
    colunas = st.columns(3)

    for i, ferramenta in enumerate(ferramentas_filtradas):
        with colunas[i % 3]:
            with st.container(border=True):
                st.subheader(ferramenta["nome"])
                st.write(ferramenta["descricao"])
                st.caption(f"Categoria: {ferramenta['categoria']}")

                st.link_button(
                    "Acessar ferramenta",
                    ferramenta["url"],
                    use_container_width=True
                )
else:
    st.warning("Nenhuma ferramenta encontrada.")

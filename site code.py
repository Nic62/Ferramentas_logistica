
import streamlit as st
import unicodedata

st.set_page_config(
    page_title="Central de Ferramentas Logística",
    page_icon="logo.png",
    layout="wide"
)

# --------------------------------
# CADASTRO DAS FERRAMENTAS
# --------------------------------

sites = [
    {
        "titulo": "Instagram",
        "descricao": "Acesse conteúdos, publicações e novidades.",
        "categoria": "Redes Sociais",
        "icone": "📸",
        "url": "https://www.instagram.com"
    },
    {
        "titulo": "LinkedIn",
        "descricao": "Rede profissional e conteúdos corporativos.",
        "categoria": "Redes Sociais",
        "icone": "💼",
        "url": "https://www.linkedin.com"
    },
    {
        "titulo": "YouTube",
        "descricao": "Acesse vídeos e conteúdos audiovisuais.",
        "categoria": "Redes Sociais",
        "icone": "▶️",
        "url": "https://www.youtube.com"
    },
    {
        "titulo": "Facebook",
        "descricao": "Acesse publicações e comunidades.",
        "categoria": "Redes Sociais",
        "icone": "🌐",
        "url": "https://www.facebook.com"
    },
    {
        "titulo": "WhatsApp",
        "descricao": "Acesse a plataforma de mensagens.",
        "categoria": "Comunicação",
        "icone": "💬",
        "url": "https://www.whatsapp.com"
    },
    {
        "titulo": "TikTok",
        "descricao": "Acesse vídeos e conteúdos digitais.",
        "categoria": "Redes Sociais",
        "icone": "🎵",
        "url": "https://www.tiktok.com"
    }
]


# --------------------------------
# NORMALIZAR PESQUISA
# --------------------------------

def normalizar(texto):
    texto = unicodedata.normalize("NFD", texto)
    return "".join(
        c for c in texto
        if unicodedata.category(c) != "Mn"
    ).casefold()


# --------------------------------
# IDENTIDADE VISUAL
# --------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F6FA;
}

/* Título principal */
.titulo {
    color: #111111 !important;
    font-size: 44px !important;
    font-weight: 900 !important;
    text-align: center;
    margin-bottom: 0;
}

/* Subtítulo */
.subtitulo {
    color: #111111 !important;
    font-size: 34px !important;
    font-weight: 900 !important;
    text-align: center;
    margin-top: 0;
}

/* Descrição do cabeçalho */
.descricao {
    color: #222222 !important;
    font-size: 17px !important;
    font-weight: 600 !important;
    text-align: center;
    margin-bottom: 25px;
}

/* Títulos dos cartões */
div[data-testid="stVerticalBlockBorderWrapper"] h2,
div[data-testid="stVerticalBlockBorderWrapper"] h3 {
    color: #111111 !important;
    font-weight: 800 !important;
}

/* Textos dos cartões */
div[data-testid="stVerticalBlockBorderWrapper"] p {
    color: #222222 !important;
    font-size: 15px !important;
}

/* Categorias */
div[data-testid="stCaptionContainer"] {
    color: #333333 !important;
}

/* Caixas */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #D1D5DB;
}

/* Botões */
div.stLinkButton > a {
    background-color: #201B50;
    color: #FFFFFF !important;
    border-radius: 8px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# CABEÇALHO COM LOGO
# --------------------------------

col1, col2, col3 = st.columns([1, 2, 1])

with col2:

    try:
        st.image("logo.png",width=260)
    except:
        st.markdown(
            "<h1 style='text-align:center'>CAOA</h1>",
            unsafe_allow_html=True
        )

    st.markdown(
        '<p class="titulo">CENTRAL DE FERRAMENTAS</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitulo">LOGÍSTICA</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="descricao">'
        'Portal de acesso a ferramentas e sistemas logísticos'
        '</p>',
        unsafe_allow_html=True
    )

st.divider()


# --------------------------------
# PESQUISA
# --------------------------------

col1, col2 = st.columns([3, 1])

with col1:
    pesquisa = st.text_input(
        "🔎 Pesquisar ferramenta",
        placeholder="Digite o nome do site..."
    )

with col2:
    categorias = ["Todas"] + sorted(
        set(s["categoria"] for s in sites)
    )

    categoria = st.selectbox(
        "Categoria",
        categorias
    )


# --------------------------------
# FILTRAR FERRAMENTAS
# --------------------------------

filtrados = []

for site in sites:

    conteudo = normalizar(
        site["titulo"] + " " +
        site["descricao"] + " " +
        site["categoria"]
    )

    if (
        normalizar(pesquisa) in conteudo
        and (
            categoria == "Todas"
            or categoria == site["categoria"]
        )
    ):
        filtrados.append(site)


# --------------------------------
# CARDS E BOTÕES
# --------------------------------

st.subheader("📌 Ferramentas disponíveis")

st.caption(f"{len(filtrados)} ferramenta(s) encontrada(s)")

if filtrados:

    colunas = st.columns(3)

    for i, site in enumerate(filtrados):

        with colunas[i % 3]:

            with st.container(border=True):

                st.markdown(
                    f"## {site['icone']} {site['titulo']}"
                )

                st.write(site["descricao"])

                st.caption(
                    f"Categoria: {site['categoria']}"
                )

                st.link_button(
                    "Acessar ferramenta ↗",
                    site["url"],
                    use_container_width=True
                )

else:

    st.warning("Nenhuma ferramenta encontrada.")


# --------------------------------
# RODAPÉ
# --------------------------------

st.divider()

st.markdown(
    "<p style='text-align:center;color:#64748b'>"
    "CAOA | Central de Ferramentas Logística"
    "</p>",
    unsafe_allow_html=True
)


from pathlib import Path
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

/* NOMES DOS SISTEMAS */
div[data-testid="stVerticalBlockBorderWrapper"] h1,
div[data-testid="stVerticalBlockBorderWrapper"] h2,
div[data-testid="stVerticalBlockBorderWrapper"] h3,
div[data-testid="stVerticalBlockBorderWrapper"] h4,
div[data-testid="stVerticalBlockBorderWrapper"] p,
div[data-testid="stVerticalBlockBorderWrapper"] span,
div[data-testid="stVerticalBlockBorderWrapper"] label,
div[data-testid="stVerticalBlockBorderWrapper"] [data-testid="stMarkdownContainer"] * {
    color: #171717 !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

/* CATEGORIAS */
div[data-testid="stCaptionContainer"] {
    color: #333333 !important;
    opacity: 1 !important;
}

/* BOTÕES */
div.stLinkButton > a {
    background-color: #201B50 !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    font-size: 14px !important;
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

    {
        "nome": "Central poka yoke",
        "categoria": "Poka Yoke",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/auth/poka-yoke/app/index.cfm"
    },
    {
        "nome": "Solicitação Peças",
        "categoria": "Logística",
        "url": "http://172.16.33.177:8501/cf/auth/home/login/chamada_ativa/solicitacao1/index.cfm"
    },
    {
        "nome": "BI logistica",
        "categoria": "Indicadores e BI",
        "url": "https://app.powerbi.com/view?r=eyJrIjoiYjJkMDhmZWItZWM0NC00MTMzLTkwZjAtNjdiMGNlMjRhOWU3IiwidCI6IjE2OTE1YmY1LTg2YmUtNDM1YS04NDhmLWNlMDJjNjA4NzliMyJ9"
    },
    {
        "nome": "Usuário poka yoke",
        "categoria": "Poka Yoke",
        "url": "http://172.16.33.177:8500/cf/auth/poka-yoke-180/index.cfm"
    },
    {
        "nome": "Poka yoke 01/11",
        "categoria": "Poka Yoke",
        "url": "http://172.16.33.177:8500/cf/auth/poka-yoke/app/index.cfm"
    },
    {
        "nome": "Etiquetas sub",
        "categoria": "Etiquetas",
        "url": "http://cf3.caoamontadora.com.br:8501/cf/auth/home/login/70_cold3/"
    },
    {
        "nome": "Banco de dados",
        "categoria": "Sistemas",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/auth/home/login/101/index.cfm"
    },
    {
        "nome": "Chamados",
        "categoria": "Sistemas",
        "url": "https://start.caoatec.com.br/sp?id=index"
    },
    {
        "nome": "Caoa Parts",
        "categoria": "Sistemas",
        "url": "https://apps.powerapps.com/play/e/default-16915bf5-86be-435a-848f-ce02c60879b3/a/31215daf-6886-4a8c-a982-452eee6eb654?tenantId=16915bf5-86be-435a-848f-ce02c60879b3&hint=a4d1ce1e-b5c6-4613-8171-b1b5f0f11b1b&sourcetime=1778683915668&source=portal#16915bf5-86be-435a-848f-ce02c60879b3&hint=8eced03f-609d-4aa1-bd67-b5f23a2455a3&sourcetime=1699281894138"
    },
    {
        "nome": "PBS",
        "categoria": "Monitoramento",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/monitor/PBS/index.cfm?modo=hist"
    },
    {
        "nome": "Veículo por estação",
        "categoria": "Monitoramento",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/monitor/PBS/pbs_estacao.cfm"
    },
    {
        "nome": "Etiquetas Small",
        "categoria": "Etiquetas",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/auth/home/login/etiqSmall/index.cfm"
    },
    {
        "nome": "PAINEL POKA YOKE",
        "categoria": "Poka Yoke",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/auth/poka-yoke-180/login.cfm"
    },
    {
        "nome": "MONITOR WHO1",
        "categoria": "Monitoramento",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/auth/poka-yoke/validar.cfm"
    },
    {
        "nome": "TRANSFERENCIA WHO1",
        "categoria": "Transferências",
        "url": "http://172.16.33.177:8501/cf/auth/poka-yoke/app/index.cfm"
    },
    {
        "nome": "TRANSFERENCIA WH180",
        "categoria": "Transferências",
        "url": "http://172.16.33.177:8500/cf/auth/poka-yoke/app/index.cfm"
    },
    {
        "nome": "MUDANÇA DE ENGENHARIA",
        "categoria": "Engenharia",
        "url": "https://apps.powerapps.com/play/e/default-16915bf5-86be-435a-848f-ce02c60879b3/a/3a7cab6f-43cc-43b3-9882-7901f562f87f?hidenavbar=true"
    },
    {
        "nome": "ALTERAÇÕES APP",
        "categoria": "Sistemas",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/auth/monitor/chamados_logistica2/catalogo.cfm"
    },
    {
        "nome": "D12 FAST",
        "categoria": "Monitoramento",
        "url": "http://cf3.caoamontadora.com.br:8500/cf/auth/monitor/D12/index.cfm?produto=&arm=ALL&armdest=ALL&ender=&enderdest=&unitizador=CP2026SET-0096&datainicio=&limite=10&filtrado=1"
    },
    {
        "nome": "FORMULARIO ENVIO",
        "categoria": "Formulários",
        "url": "https://app.produttivo.com.br/works"
    }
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
    categorias = ["Todas"] + sorted(
        set(item["categoria"] for item in ferramentas)
    )

    categoria_selecionada = st.selectbox(
        "Filtrar por categoria",
        categorias
    )


# ==========================================
# FILTRAGEM
# ==========================================

ferramentas_filtradas = []

for ferramenta in ferramentas:

    nome_bate = (
        pesquisa.lower() in ferramenta["nome"].lower()
    )

    categoria_bate = (
        categoria_selecionada == "Todas"
        or ferramenta["categoria"] == categoria_selecionada
    )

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


# ==========================================
# PLANILHA UNIFICADA
# ==========================================

st.divider()

st.subheader("Acesso à rede interna")

st.markdown(
    "**PLANILHA UNIFICADA**"
)

st.write(
    "Localização: `\\\\srvfs3aps\\Pasta_Publica\\Segurança do Trabalho`"
)

st.caption(
    "Este atalho é de rede interna e deve ser aberto pelo Explorador de Arquivos do Windows."
)

from pathlib import Path

import streamlit as st


# ==========================================
# CONFIGURAÇÕES
# ==========================================

PASTA_ATUAL = Path(__file__).parent
CAMINHO_LOGO = PASTA_ATUAL / "Logotipo.webp"

st.set_page_config(
    page_title="Central de Ferramentas Logística",
    page_icon=str(CAMINHO_LOGO) if CAMINHO_LOGO.exists() else "🧰",
    layout="wide"
)


# ==========================================
# ESTILO
# ==========================================

st.markdown(
    """
    <style>
    /* FUNDO DA PÁGINA */
    .stApp {
        background-color: #F4F6FA;
    }

    /* LIMITA E CENTRALIZA O CONTEÚDO */
    .block-container {
        max-width: 1400px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* TÍTULO PRINCIPAL */
    .titulo {
        color: #111111 !important;
        font-size: 44px !important;
        font-weight: 900 !important;
        line-height: 1.1 !important;
        margin: 8px 0 0 0 !important;
        text-align: center;
    }

    /* SUBTÍTULO */
    .subtitulo {
        color: #201B50 !important;
        font-size: 34px !important;
        font-weight: 900 !important;
        line-height: 1.1 !important;
        margin: 5px 0 14px 0 !important;
        text-align: center;
    }

    /* DESCRIÇÃO */
    .descricao {
        color: #333333 !important;
        font-size: 17px !important;
        font-weight: 600 !important;
        margin-bottom: 20px !important;
        text-align: center;
    }

    /* CARTÕES */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border: 1px solid #B8BEC9 !important;
        border-radius: 14px !important;
        box-shadow: 0 3px 10px rgba(32, 27, 80, 0.08) !important;
        transition:
            transform 0.2s ease,
            box-shadow 0.2s ease;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(32, 27, 80, 0.14) !important;
    }

    /* TÍTULOS DOS SISTEMAS */
    div[data-testid="stVerticalBlockBorderWrapper"] h1,
    div[data-testid="stVerticalBlockBorderWrapper"] h2,
    div[data-testid="stVerticalBlockBorderWrapper"] h3,
    div[data-testid="stVerticalBlockBorderWrapper"] h4 {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        font-weight: 800 !important;
        opacity: 1 !important;
        text-shadow: none !important;
    }

    /* CATEGORIAS */
    div[data-testid="stCaptionContainer"] p {
        color: #444444 !important;
        -webkit-text-fill-color: #444444 !important;
        font-weight: 500 !important;
        opacity: 1 !important;
    }

    /* BOTÕES */
    div.stLinkButton > a {
        background-color: #201B50 !important;
        border: 1px solid #201B50 !important;
        border-radius: 8px !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        transition:
            background-color 0.2s ease,
            border-color 0.2s ease;
    }

    div.stLinkButton > a:hover {
        background-color: #342C7A !important;
        border-color: #342C7A !important;
    }

    div.stLinkButton > a p,
    div.stLinkButton > a span {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }

    /* CAMPOS DE PESQUISA E FILTRO */
    div[data-baseweb="input"] > div,
    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border-radius: 8px !important;
    }

    /* AJUSTE PARA CELULAR */
    @media (max-width: 768px) {
        .titulo {
            font-size: 32px !important;
        }

        .subtitulo {
            font-size: 26px !important;
        }

        .descricao {
            font-size: 15px !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# LOGO
# ==========================================

col_logo_esquerda, col_logo, col_logo_direita = st.columns([1, 2, 1])

with col_logo:
    if CAMINHO_LOGO.exists():
        st.image(str(CAMINHO_LOGO), width=380)
    else:
        st.info(
            "Adicione o arquivo 'Logotipo.webp' na mesma pasta deste código."
        )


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
    """
    <p class="descricao">
        Portal de acesso rápido aos sistemas e ferramentas da logística
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# LISTA DE SISTEMAS
# ==========================================

ferramentas = [
    {
        "nome": "Solicitação Peças WH180",
        "categoria": "TODOS",
        "url": (
            "http://172.16.33.177:8501/cf/auth/home/login/"
            "chamada_ativa/solicitacao1/index.cfm"
        )
    },
    {
        "nome": "BI Logística",
        "categoria": "TODOS",
        "url": (
            "https://app.powerbi.com/view?"
            "r=eyJrIjoiYjJkMDhmZWItZWM0NC00MTMzLTkwZjAtNjdiMGNlMjRhOWU3IiwidCI6"
            "IjE2OTE1YmY1LTg2YmUtNDM1YS04NDhmLWNlMDJjNjA4NzliMyJ9"
        )
    },
    {
        "nome": "POKA YOKE 180",
        "categoria": "PRÉDIO WH180",
        "url": (
            "http://172.16.33.177:8500/"
            "cf/auth/poka-yoke-180/index.cfm"
        )
    },
    {
        "nome": "Poka Yoke 01/10",
        "categoria": "PRÉDIO WH01/WH10",
        "url": (
            "http://172.16.33.177:8500/"
            "cf/auth/poka-yoke/app/index.cfm"
        )
    },
    {
        "nome": "Etiquetas Sub - Antigas",
        "categoria": "PRÉDIO WH180",
        "url": (
            "http://cf3.caoamontadora.com.br:8501/"
            "cf/auth/home/login/70_cold3/"
        )
    },
    {
        "nome": "Banco de Dados",
        "categoria": "TODOS",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/auth/home/login/101/index.cfm"
        )
    },
    {
        "nome": "Chamados",
        "categoria": "TODOS",
        "url": "https://start.caoatec.com.br/sp?id=index"
    },
    {
        "nome": "CAOA Parts",
        "categoria": "TODOS",
        "url": (
            "https://apps.powerapps.com/play/e/"
            "default-16915bf5-86be-435a-848f-ce02c60879b3/"
            "a/31215daf-6886-4a8c-a982-452eee6eb654?"
            "tenantId=16915bf5-86be-435a-848f-ce02c60879b3&"
            "hint=a4d1ce1e-b5c6-4613-8171-b1b5f0f11b1b&"
            "sourcetime=1778683915668&source=portal"
            "#16915bf5-86be-435a-848f-ce02c60879b3&"
            "hint=8eced03f-609d-4aa1-bd67-b5f23a2455a3&"
            "sourcetime=1699281894138"
        )
    },
    {
        "nome": "PBS",
        "categoria": "TODOS",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/monitor/PBS/index.cfm?modo=hist"
        )
    },
    {
        "nome": "Veículo por Estação",
        "categoria": "TODOS",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/monitor/PBS/pbs_estacao.cfm"
        )
    },
    {
        "nome": "Etiquetas Small",
        "categoria": "PRÉDIO WH04",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/auth/home/login/etiqSmall/index.cfm"
        )
    },
    {
        "nome": "Painel Poka Yoke",
        "categoria": "PRÉDIO WH01/WH10",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/auth/poka-yoke-180/login.cfm"
        )
    },
    {
        "nome": "Central Poka Yoke",
        "categoria": "PRÉDIO WH01",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/auth/poka-yoke/validar.cfm"
        )
    },
    {
        "nome": "Transferência WH01",
        "categoria": "PRÉDIO WH01",
        "url": (
            "http://172.16.33.177:8501/"
            "cf/auth/poka-yoke/app/index.cfm"
        )
    },
    {
        "nome": "Mudança de Engenharia",
        "categoria": "TODOS",
        "url": (
            "https://apps.powerapps.com/play/e/"
            "default-16915bf5-86be-435a-848f-ce02c60879b3/"
            "a/3a7cab6f-43cc-43b3-9882-7901f562f87f?"
            "hidenavbar=true"
        )
    },
    {
        "nome": "Alterações Logística",
        "categoria": "TODOS",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/auth/monitor/chamados_logistica2/catalogo.cfm"
        )
    },
    {
        "nome": "D12 FAST",
        "categoria": "PRÉDIO WH01",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/auth/monitor/D12/index.cfm?"
            "produto=&arm=ALL&armdest=ALL&ender=&enderdest=&"
            "unitizador=CP2026SET-0096&datainicio=&limite=10&filtrado=1"
        )
    },
    {
        "nome": "Relatório Nacionais",
        "categoria": "TODOS",
        "url": "https://app.produttivo.com.br/works"
    },
    {
        "nome": "D14 FAST",
        "categoria": "TODOS",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/auth/monitor/D14/auxi/login_logistica.cfm"
        )
    },
    {
        "nome": "Job Alloment",
        "categoria": "TODOS",
        "url": (
            "http://cf3.caoamontadora.com.br:8500/"
            "cf/auth/monitor/jobAlloment_New/index.cfm"
        )
    },
    {
        "nome": "Chamada Ativa Bancos",
        "categoria": "PRÉDIO WH10",
        "url": (
            "http://172.16.33.177:8501/"
            "cf/auth/home/login/chamada_ativa_bancos/index.cfm"
        )
    },
    {
        "nome": "Validação Módulos",
        "categoria": "PRÉDIO WH180",
        "url": (
            "http://172.16.33.177:8501/"
            "cf/auth/home/login/chamada_ativa_modulos/"
            "coletor_validacao/coletor.cfm"
        )
    },
    {
        "nome": "TOTVS Protheus",
        "categoria": "TODOS",
        "url": (
            "https://193776-vpn.protheus.cloudtotvs.com.br:4010/webapp/"
        )
    }
]


# ==========================================
# PESQUISA E FILTROS
# ==========================================

col_pesquisa, col_categoria = st.columns([2, 1])

with col_pesquisa:
    pesquisa = st.text_input(
        "🔎 Pesquisar ferramenta",
        placeholder="Digite o nome do sistema..."
    )

with col_categoria:
    categorias = [
        "TODOS",
        "PRÉDIO WH01",
        "PRÉDIO WH04",
        "PRÉDIO WH10",
        "PRÉDIO WH01/WH10",
        "PRÉDIO WH180"
    ]

    categoria_selecionada = st.selectbox(
        "🏢 Selecione o prédio",
        categorias
    )


# ==========================================
# REGRAS DE EXIBIÇÃO POR PRÉDIO
# ==========================================

mapa_predios = {
    "TODOS": [
        "TODOS",
        "PRÉDIO WH01",
        "PRÉDIO WH04",
        "PRÉDIO WH10",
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
    "PRÉDIO WH10": [
        "TODOS",
        "PRÉDIO WH10",
        "PRÉDIO WH01/WH10"
    ],
    "PRÉDIO WH01/WH10": [
        "TODOS",
        "PRÉDIO WH01",
        "PRÉDIO WH10",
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

if categoria_selecionada == "TODOS":

    ferramentas_filtradas = [
        f for f in ferramentas
        if pesquisa.lower() in f["nome"].lower()
    ]

else:

    ferramentas_filtradas = [
        f for f in ferramentas
        if pesquisa.lower() in f["nome"].lower()
        and (
            f["categoria"] == categoria_selecionada
            or f["categoria"] == "TODOS"
        )
    ]

ferramentas_filtradas.sort(
    key=lambda x: x["nome"].lower()
)


# ==========================================
# EXIBIÇÃO DOS CARTÕES
# ==========================================

st.subheader("Ferramentas disponíveis")

st.caption(
    f"{len(ferramentas_filtradas)} ferramenta(s) encontrada(s)"
)

if ferramentas_filtradas:
    quantidade_colunas = 3

    for inicio in range(
        0,
        len(ferramentas_filtradas),
        quantidade_colunas
    ):
        colunas = st.columns(quantidade_colunas)

        ferramentas_da_linha = ferramentas_filtradas[
            inicio:inicio + quantidade_colunas
        ]

        for coluna, ferramenta in zip(
            colunas,
            ferramentas_da_linha
        ):
            with coluna:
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
    st.warning(
        "Nenhuma ferramenta foi encontrada com os filtros selecionados."
    )


# ==========================================
# RODAPÉ
# ==========================================

st.divider()

st.caption(
    "Central de Ferramentas da Logística"
)

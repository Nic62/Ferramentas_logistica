# --------------------------------
# CABEÇALHO COM LOGO CAOA
# --------------------------------

col1, col2, col3 = st.columns([1, 2, 1])

with col2:

    st.image("logo.png", width=260)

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

import streamlit as st

app = st.navigation(
    {"Menus": [
        st.Page("pages/Clasificacao_UI.py", default=True, title="Execução de testes", icon=":material/star:"),
        st.Page("pages/Detalhes_UI.py", title="Detalhamento dos resultados", icon=":material/folder_info:"),
        st.Page("pages/Prompt_Visualization.py", title="Prompts utilizados", icon=":material/article:"),
        st.Page("pages/Prompts_UI.py", title="Cadastro de prompts", icon=":material/edit:")
    ]},
    position="sidebar",
    expanded=True
)

app.run()

import streamlit as st

st.title("PROMPTS UTILIZADOS")

if 'prompts_utilizados' in st.session_state:
    st.write("Clique no prompt para expandir e ver o conteúdo completo.")
    st.dataframe(st.session_state['prompts_utilizados'], 
                 use_container_width=True, 
                 hide_index=True, 
                 row_height=150, 
                 height=st.session_state['prompts_utilizados'].shape[0]*150 + 37, 
                 column_config={"ID": st.column_config.Column(width=45, pinned=True, disabled=True)})
else:
    st.error("Nenhum prompt disponível.")
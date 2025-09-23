from scipy import stats
import streamlit as st

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from Modules.prompt_interface import *

st.set_page_config(page_title="Prompts")

db_config = st.session_state.get('db_config', None)
db_interface = PromptInterface(db_config)

st.title("GERENCIAMENTO DE PROMPTS")

def refresh_prompts():
    global prompts_disponiveis
    prompts_disponiveis = db_interface.read_all()

prompts_disponiveis = db_interface.read_all()
@st.dialog("Deletar Prompt", on_dismiss=refresh_prompts)
def delete_prompt_dialog(prompt_id):
    st.write("Você tem certeza que deseja deletar este prompt?")
    if st.button("Confirmar", width="stretch", type="primary"): 
        if prompt_id:
            db_interface.delete_prompt(prompt_id)
            st.success("Prompt deletado com sucesso!")
        else:
            st.error("Nenhum prompt selecionado para deletar.")


if prompts_disponiveis:
    for prompt in prompts_disponiveis:
        p_c = st.container(border=True)
        with p_c:

            c1, c2 = st.columns([16, 3])

            c1.markdown(f"### **{prompt[0]} - {prompt[1]}**")
            c2.button(key=f'delete_prompt_{prompt[0]}', label="Deletar", on_click=delete_prompt_dialog, args=(prompt[0],),type='primary', width="stretch", use_container_width=True, disabled=False)
            st.markdown(f"> {prompt[2]}")
            st.markdown(f"> [Dados do paciente]")
            st.markdown(f"> [Regras de resposta]")
            st.markdown(f"*Criado em: {prompt[3]}*")
else:
    st.write("Nenhum prompt cadastrado.")

st.divider()

@st.dialog("Adicionar Novo Prompt", width="large", on_dismiss=refresh_prompts)
def add_new_prompt():
    with st.form("new_prompt_form"):
        name = st.text_input("Nome do Prompt")
        prompt_text = st.text_area("Texto do Prompt")
        submitted = st.form_submit_button("Adicionar")
        if submitted:
            db_interface.create_prompt(name, prompt_text)
            st.success("Prompt adicionado com sucesso!")

st.button("Criar Novo Prompt", on_click=add_new_prompt, width="stretch", type="primary")
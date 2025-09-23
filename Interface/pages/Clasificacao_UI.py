import streamlit as st

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from Modules.model_answer import *
from Modules.prompt_creation import *
from Modules.prompt_interface import *
from Modules.querie_exec import *
from Modules.statistics import *
from Modules.table_processing import *

db_config = {
    'dbname': 'classification_app',
    'user': 'postgres',
    'password': 'postgres',
    'host': 'localhost',
    'port': 5432
}

prompt_interface = PromptInterface(db_config)

st.set_page_config(page_title="Classificação de Risco", layout="wide")


def my_progress_callback(progress, current_query, total_queries):
    progress_bar.progress(progress)
    status_text.subheader(f"Progresso: {(current_query/total_queries):.2%}% ({current_query}/{total_queries})")
    if current_query == total_queries:
        status_text.subheader("Processo concluído!")

if 'db_config' not in st.session_state:
    st.session_state['db_config'] = db_config

if 'main_patient_data' not in st.session_state:
    st.session_state['main_patient_data'] = None

if 'final_statistics' not in st.session_state:
    st.session_state['final_statistics'] = None
    st.session_state['has_results'] = False

if 'model_results' not in st.session_state:
    st.session_state['model_results'] = None

st.session_state['lock_inputs'] = False

#=====================================================================

st.title("CLASSIFICANDO RISCO COM LLMS")

st.write("Faça upload da tabela de informações dos pacientes")

data = st.file_uploader("Upload CSV", type=["csv"])
if 'main_patient_data' in st.session_state and st.session_state['main_patient_data'] is not None:
    data = st.session_state['main_patient_data']

if data is not None:
    if type(data) is not pd.DataFrame:
        data = pd.read_csv(data)
    st.session_state['main_patient_data'] = data
    st.write("Tabela de informações dos pacientes:")
    st.dataframe(data)

#=====================================================================
start_button = False
st.header("Parâmetros")
col1, col2, col3 = st.columns(3)

with col1:
    modelos = ["Todos"]
    try:
        modelos.extend(get_ollama_models())
    except Exception as e:
        st.error(f"Erro ao obter modelos: {e}")
    modelo = st.selectbox("Selecione o modelo", options=modelos, disabled=st.session_state.get("lock_inputs", False), help="Selecione o LLM a ser utilizado nos testes.")

#---------------------------------------------------------------------

with col2:
    prompts = [(0, "Todos")]
    prompts_db = prompt_interface.read_all()
    for x in prompts_db:
        prompts.append((x[0], x[1]))
    prompt = st.selectbox("Selecione o prompt", options=prompts, format_func= lambda p: p[1], disabled=st.session_state.get("lock_inputs", False), help="Selecione o prompt a ser utilizado nos testes.")

#---------------------------------------------------------------------

with col3:
        validation_n = st.number_input("Número de validação", min_value=1, value=1, max_value=20, disabled=st.session_state.get("lock_inputs", False), help="Selecione o número de validação cruzada para os testes. Isto é, quantas vezes cada caso deve ser testado (A 'moda' das respostas será considerada a resposta final).")

#=====================================================================

if data is not None:
    slices = st.slider("Selecione o intervalo de linhas", 0, len(data) - 1, (0, len(data) - 1), disabled=st.session_state.get("lock_inputs", False), help="Selecione o intervalo de linhas da tabela de informações dos pacientes para processar. Útil para testar com um subconjunto dos dados.")
#---------------------------------------------------------------------

model_results = None
start_button = st.button("Iniciar processamento", type="primary", width="stretch")


st.divider()
 
if start_button:

    if data is None:
        st.error("Por favor, faça upload da tabela de informações dos pacientes.")
        st.stop()

    st.session_state['lock_inputs'] = True

    text = "NÃO SAIA DESTA TELA! - Clique para acompanhar o andamento"
    with st.status(text):

        status_text = st.subheader("Inicializando")
        progress_bar = st.progress(0)
        if progress_bar.progress == 100:
            text = "Finalizado!"

        data, correct_answers = process_csv_table(data, slices=slices)
        st.session_state['correct_answers'] = correct_answers[["ID", "Classificacao_Correta"]]

        test_cases_prompts = merge_information(prompt_interface=prompt_interface,
                                        test_cases_df=data,
                                        prompts_to_use=prompt[0])
        
        test_cases_prompts = add_answering_rules(test_cases_prompts)

        query_models.progress_callback = my_progress_callback

        model_results = query_models(test_cases_prompts,
                                    validation=validation_n,
                                    model=modelo,
                                    verbose=4 
                                    )

        final_statistics = calculate_accuracy(model_results, correct_answers)

    st.header("Estatísticas Finais:")
    st.dataframe(final_statistics)

    st.session_state['final_statistics'] = final_statistics
    st.session_state['model_results'] = model_results
    st.session_state['prompts_utilizados'] = test_cases_prompts
    st.session_state['has_results'] = True

if st.session_state['has_results'] and start_button == False:

    final_statistics = st.session_state['final_statistics']
    # status_text= st.subheader("Processo concluído!")
    # progress_bar =st.progress(100)
    st.header("Estatísticas Finais:")
    st.dataframe(final_statistics)
    
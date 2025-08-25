import streamlit as st

st.title("DETALHAMENTO DOS RESULTADOS")

if 'model_results' in st.session_state:
    st.subheader("Divisão por modelo")
    final_statistics = st.session_state['final_statistics']
    model_results = st.session_state['model_results']
    if final_statistics is not None and model_results is not None:

        tabs= st.tabs([m.model for m in model_results])
        for i, m in enumerate(model_results):
            with tabs[i]:
                st.subheader(f"Estatísticas Finais - {m.model}")
                st.dataframe(final_statistics[final_statistics['Model'] == m.model].reset_index(drop=True), use_container_width=True, hide_index=True)
                prompts = map(lambda p: ("P" +  p[1:]).replace("_", " "), [str(p) for p in final_statistics[final_statistics['Model'] == m.model]["Prompt"].tolist()])
                prompts = list(prompts)
                prompt_tabs = st.tabs(prompts)  
                _, prompt_stats = m.get_case_responses()

                for j, prompt in enumerate(prompts):
                    with prompt_tabs[j]:
                        st.subheader(f"Detalhes do Prompt - {prompt}")
                        st.dataframe(prompt_stats[j], hide_index=True)

        st.subheader("ADICIONAR JUSTIFICATIVAS")

    else:
        st.write("Nenhum resultado disponível.")
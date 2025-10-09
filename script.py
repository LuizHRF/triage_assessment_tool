
import pandas as pd
from Modules.table_processing import process_csv_table, save_results_to_csv
from Modules.prompt_creation import add_answering_rules
from Modules.querie_exec import query_models

#@override to avoid using psql
def merge_information(prompts: pd.DataFrame, 
                      test_cases_df: pd.DataFrame,
                      prompts_to_use: list[int] = None
                      ) -> pd.DataFrame:

    case_ids = test_cases_df["ID"]
    test_cases_df = test_cases_df.drop(columns=["ID"])

    result_df = pd.DataFrame()
    for _, prompt_row in prompts.iterrows():
        prompt_text = prompt_row["prompt_text"]
        prompt_col = f"prompt_{prompt_row['id']}"
        result_df[prompt_col] = [
            f"{prompt_text} \n" +
            "".join([f"{col}: {row[col]}\n" for col in test_cases_df.columns if pd.notna(row[col])])
            for _, row in test_cases_df.iterrows()
        ]
    return pd.concat([case_ids, result_df], axis=1)

data = pd.read_csv("extras/test_cases.csv")
info, correct_answers = process_csv_table(data, slices=(2, 6))

prompts = pd.DataFrame([
    {
        "id": 1,
        "name": "Prompt Instrucional",
        "prompt_text": "Você é um sistema inteligente de apoio a decisão clínica. Sua tarefa é classificar pacientes segundo o Protocolo de Triagem de Manchester (MTS), com base nas informações fornecidas sobre a queixa principal, sintomas, sinais vitais e possivelmente uma anamnese. O MTS organiza os pacientes em categorias de prioridade com base em critérios clínicos padronizados, e cada categoria define um tempo máximo recomendado para atendimento. A seguir estão os dados do paciente, identifique a categoria mais apropriada (ex: Vermelho, Laranja, Amarelo, Verde ou Azul) e justifique a escolha com base nos critérios do MTS.",
        "created_at": "2024-06-01"
    },
    {
        "id": 2,
        "name": "Prompt de tarrefa direta",
        "prompt_text": "Classifique pacientes segundo o Protocolo de Triagem de Manchester (MTS) com base nas informações fornecidas. Indique a categoria mais apropriada (Vermelho, Laranja, Amarelo, Verde ou Azul) e justifique a escolha.",
        "created_at": "2024-06-02"
    },
])

test_cases_prompts = merge_information(prompts, info)
test_cases_prompts = add_answering_rules(test_cases_prompts)

model_results = query_models(test_cases_prompts, 
                       validation=1, 
                       model="Todos",
                       verbose=3
                       )

save_results_to_csv(model_results, correct_answers=correct_answers)

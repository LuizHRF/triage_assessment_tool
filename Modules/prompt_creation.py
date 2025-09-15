import pandas as pd

from Modules.prompt_interface import PromptInterface

def merge_information(prompt_interface: PromptInterface, 
                      test_cases_df: pd.DataFrame,
                      prompts_to_use: list[int] = None
                      ) -> pd.DataFrame:
    """
    Recovers all prompts from the database using PromptInterface and associates them with test case information.

    Args:
        prompt_interface (PromptInterface): An instance to interact with the prompt database.
        test_cases_df (pd.DataFrame): DataFrame containing all test case information.

    Returns:
        dict: Dictionary with prompt IDs as keys and a tuple (prompt, test_cases) as values.
    """

    if prompts_to_use is None or prompts_to_use == 0:
        prompts = prompt_interface.read_all_df()
    else:
        prompts = prompt_interface.read_one_df(prompts_to_use)
        print(prompts)

    case_ids = test_cases_df["ID"]
    test_cases_df = test_cases_df.drop(columns=["ID"])

    result_df = pd.DataFrame()
    for _, prompt_row in prompts.iterrows():
        prompt_text = prompt_row["prompt_text"]
        prompt_col = f"prompt_{prompt_row['id']}"
        result_df[prompt_col] = [
            f"{prompt_text} \n" +
            " ".join([f"{col}: {row[col]}\n" for col in test_cases_df.columns if pd.notna(row[col])])
            for _, row in test_cases_df.iterrows()
        ]
    return pd.concat([case_ids, result_df], axis=1)

def add_answering_rules(prompts: pd.DataFrame):
    rules = """Com base nessas informações, qual é a cor de atendimento do paciente?
 Não utilize emojis ou outros caracteres na resposta e escreva a explicação em texto corrido.
 Responda no formato json: {"resposta": "r", "explicacao": "e"}"""
 
    for col in prompts.columns[1:]:
        prompts[col] = prompts[col].astype(str) + "\n" + rules
    
    return prompts
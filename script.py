
import pandas as pd
from Modules.table_processing import process_csv_table, save_results_to_csv
from Modules.prompt_interface import PromptInterface
from Modules.prompt_creation import merge_information, add_answering_rules
from Modules.querie_exec import query_models

data = pd.read_csv("extras/test_cases.csv")
info, correct_answers = process_csv_table(data, slices=(2, 6))

db_config = {
    'dbname': 'classification_app',
    'user': 'postgres',
    'password': 'postgres',
    'host': 'localhost',
    'port': 5432
}

prompt_interface = PromptInterface(db_config)

test_cases_prompts = merge_information(prompt_interface, info)
#test_cases_prompts = add_document_references(test_cases_prompts, rag)
test_cases_prompts = add_answering_rules(test_cases_prompts)

model_results = query_models(test_cases_prompts, 
                       validation=1, 
                       model="Todos",
                       verbose=2
                       )

save_results_to_csv(model_results, correct_answers=correct_answers)

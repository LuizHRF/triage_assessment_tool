import pandas as pd

def process_csv_table(data: pd.DataFrame, slices: tuple = None):
    """
    Processes a DataFrame by optionally slicing rows, separating the last two columns as results, and returning both the main features and results DataFrames.

    Args:
        data (pd.DataFrame): Input DataFrame.
        slices (list, optional): List of row indices to select. Defaults to None.

    Returns:
        tuple: (information, results_df)
            - information: DataFrame with all columns except the last two.
            - results_df: DataFrame with 'ID' and the last two columns.
    """

    if slices:
        data = data.iloc[slices[0]:slices[1], :]
        

    information = data.iloc[:, :-2].reset_index(drop=True)
    results_df = data.iloc[:, -2:].reset_index(drop=True)
    results_df = pd.concat([information["ID"], results_df], axis=1)

    return information, results_df
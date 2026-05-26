import pandas as pd

# now lets load the dataset

def load_data(file_path):
    # if the file belongs to csv category
    if str(file_path).endswith(".csv"):
        return pd.read_csv(file_path)
    # if the file belongs to excel category
    elif str(file_path).endswith((".xlsx", ".xls")):
        return pd.read_excel(file_path)
    # if the file belongs to json
    elif str(file_path).endswith(".json"):
        return pd.read_json(file_path)
    else:
        raise ValueError("Invalid file path")
from src.loader import load_data
from src.analyser import analyse_data
from src.cleaner import clean_column_names
from src.cleaner import handle_missing_values
from src.cleaner import handle_string_datatype
from src.cleaner import handle_float_precision
from src.outlier_handler import handle_outliers


def run_pipeline(file_path):
    data = load_data(file_path)

    data = clean_column_names(data)
    data = handle_string_datatype(data)
    data = handle_missing_values(data)
    data = analyse_data(data)
    data = handle_outliers(data)
    data = handle_float_precision(data, decimal_places=2)

    return data
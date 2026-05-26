import pandas as pd



"""
Lets load a function that actually reads the column names, 
removes white spaces from the column names, 
converts the column names to lower case, 
replaces white spaces with underscores 
"""
def clean_column_names(data):

    data.columns = (
        data.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return data

"""
now lets create a function to handle missing values, if the missing percentage is less than or equal to 5% lets simply remove them
if the missing percentage is more than 5% lets use statistical methods like mean, median and mode of that column to fill missing values
for numerical columns lets use mean
for categorical columns lets use mode

"""

def handle_missing_values(data):

    for col in data.columns:
        #lets calculate missing values percentage in the dataset
        missing_percentage = data[col].isnull().mean() * 100

        # lets simply delete the rows if the missing values are less than 5 %
        if missing_percentage <= 5:
            data = data.dropna(subset=[col])
        
        # if the missing percentage is more than 5 % lets use statistical methods like mean, median and mode of that column to fill missing values
        # for numerical columns lets use mean
        # for categorical columns lets use mode
        elif missing_percentage <= 20:

            if pd.api.types.is_numeric_dtype(data[col]):
                data[col] = data[col].fillna(data[col].median())

            else:
                data[col] = data[col].fillna(data[col].mode()[0])

    return data



def handle_string_datatype(data):
    for col in data.select_dtypes(include='object').columns:
        
        # step 1 — strip and lowercase
        data[col] = data[col].str.strip().str.lower()
        
        # step 2 — skip high-cardinality columns (names, IDs, etc.)
        unique_vals = list(data[col].dropna().unique())
        if len(unique_vals) > 20:
            continue
        
        # step 3 — group by first character, pick longest as the "standard"
        groups = {}
        for val in unique_vals:
            key = str(val)[0]  # first character
            if key not in groups:
                groups[key] = []
            groups[key].append(val)
        
        # step 4 — build mapping: everything → longest in its group
        mapping = {}
        for key, variants in groups.items():
            longest = max(variants, key=len)
            for variant in variants:
                if variant != longest:
                    mapping[variant] = longest
        
        if mapping:
            data[col] = data[col].map(lambda x: mapping.get(x, x))
    
    return data



def handle_float_precision(data, decimal_places=2):
    data = data.copy()

    float_columns = data.select_dtypes(include=["float"]).columns

    for col in float_columns:
        data[col] = data[col].round(decimal_places)

    return data




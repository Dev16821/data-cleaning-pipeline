import numpy as np

# now lets analyse the dataset
def analyse_data(data): 

    #if there are any missing values lets print at which columns there are missing columnms
    if np.sum(data.isnull().sum()) > 0:
        print("Columns with missing values:")
        missing = data.isnull().sum()
        print(missing[missing > 0])

    print("================================\n")
    #lets print dataset information
    print("Dataset information:")
    data.info()
    print("================================\n")

    #lets print the statistical summary of the dataset
    print(f"Statistical summary of the dataset:\n{data.describe()}\n")
    print("================================\n")

    
    # now lets check datatypes of columns
    print(f"Datatypes of columns:\n{data.dtypes}\n")
    print("================================\n")

    # now lets check the shape of the dataset
    print(f"Shape of the dataset:\n{data.shape}\n")
    print("================================\n")

    # now lets check the number of rows and columns
    print(f"Number of rows: {data.shape[0]}\n")
    print(f"Number of columns: {data.shape[1]}\n")
    print("================================\n")
    
    return data

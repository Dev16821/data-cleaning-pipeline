from src.pipeline import run_pipeline
import os
from src.memory_cleaner import clear_memory


def main():
    # lets get the file path from the user 
    datafile = "./data/raw_data/healthcare_messy_dataset.csv"
    #lets clean the data
    clean_data = run_pipeline(datafile)

    #lets get the datafile name
    datafile_name = os.path.basename(datafile)


    #lets check if there is an cleaned data folder, if not create one
    if not os.path.exists("./data/cleaned_data"):
        os.makedirs("./data/cleaned_data")
    #lets save the cleaned data to a new file
    clean_data.to_csv(f"./data/cleaned_data/cleaned_{datafile_name}", index=False)
    print(f"Data cleaned and saved to ./data/cleaned_data/cleaned_{datafile_name}")
    #lets clear memory
    clear_memory(clean_trash=True)

    


if __name__ == "__main__":
    main()
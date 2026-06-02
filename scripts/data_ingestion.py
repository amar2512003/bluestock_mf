import pandas as pd
import os

DATA_PATH = "data/raw"

for file in os.listdir(DATA_PATH):

    if file.endswith(".csv"):

        file_path = os.path.join(DATA_PATH, file)

        df = pd.read_csv(file_path)

        print("\n" + "="*50)
        print(file)

        print("\nShape:")
        print(df.shape)

        print("\nDtypes:")
        print(df.dtypes)

        print("\nHead:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())
import pandas as pd
from config import IGNORE_COLUMNS

def preprocess_data(df):
    df = df.copy()
    df = df.drop_duplicates()

    numeric_columns = df.select_dtypes(include="number").columns
    df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].median())

    categorical_columns = df.select_dtypes(include="object").columns
    df[categorical_columns] = df[categorical_columns].fillna("Unknown")

    return df
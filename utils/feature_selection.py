from config import MODEL_COLUMNS

def feature_selection(df):

    available_columns = [
        col for col in MODEL_COLUMNS
        if col in df.columns
    ]
    return df[available_columns]
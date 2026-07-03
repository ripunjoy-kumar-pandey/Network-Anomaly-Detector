from sklearn.ensemble import IsolationForest
from utils.feature_selection import feature_selection

def train_model(df,contamination):
    numeric_df = feature_selection(df)
    numeric_df = numeric_df.fillna(0)

    model = IsolationForest(
        contamination=contamination,
        random_state=42
    )

    prediction = model.fit_predict(numeric_df)

    return prediction
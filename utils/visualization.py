import matplotlib.pyplot as plt
import numpy as np
from config import HEATMAP_COLUMNS

def plot_histogram(df,column):
    fig,ax = plt.subplots(figsize=(10,5))

    ax.hist(
        df[column],
        bins=30,
        edgecolor="black"
    )
    ax.set_title(f"{column} Distribution")
    ax.set_xlabel(column)
    ax.set_ylabel("Frequency")
    ax.grid(True)

    return fig

def plot_boxplot(df,column):
    fig,ax = plt.subplots(figsize=(10,2))
    ax.boxplot(df[column],vert=False)
    ax.set_title(f"{column} Boxplot")
    return fig

def plot_heatmap(df):
    available_columns = [
        col for col in HEATMAP_COLUMNS
        if col in df.columns
    ]
    corr = df[available_columns].corr()
    fig, ax = plt.subplots(figsize=(10,8))
    cax = ax.imshow(corr,cmap="coolwarm")

    ax.set_xticks(np.arange(corr.shape[1]))
    ax.set_yticks(np.arange(corr.shape[0]))

    ax.set_xticklabels(corr.columns,rotation=90)
    ax.set_yticklabels(corr.columns)

    fig.colorbar(cax)
    plt.tight_layout()
    return fig

def plot_prediction_pie(df):
    fig,ax = plt.subplots(figsize=(6,6))
    counts = df["Prediction"].value_counts()
    ax.pie(
        counts,
        labels = counts.index,
        autopct = "%1.1f%%",
        startangle = 90
    )
    ax.set_title("Prediction Distribution")
    return fig
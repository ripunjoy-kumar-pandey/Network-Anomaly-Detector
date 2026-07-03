# Network Anomaly Detector
This project was developed to understand how machine learning can be used to identify unusual patterns in network traffic through an interactive web application.


A Machine Learning based web application that detects suspicious network traffic using the Isolation Forest algorithm.
The application allows users to upload a network traffic dataset, perform basic exploratory data analysis, visualize important features, and identify anomalous records through an interactive Streamlit interface.

## Features
- Upload network traffic CSV files
- Preview uploaded dataset
- Display dataset information and summary statistics
- Analyze selected numerical features
- Visualize data using histograms, box plots, and correlation heatmaps
- Detect anomalies using Isolation Forest
- View prediction summary
- Download detected anomalies as a CSV file

## Tech Stack
- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

## Project Structure

The project is divided into different modules to keep the code organized.

- **app.py** – Main Streamlit application.
- **config.py** – Stores important feature names and configuration values.
- **models/** – Contains the Isolation Forest model.
- **utils/** – Includes data loading, preprocessing, feature selection, and visualization functions.
- **data/** – Used to store the dataset locally (not uploaded to GitHub).
- **assets/** – Stores screenshots used in the README.

## How It Works

1. The user uploads a network traffic dataset in CSV format.
2. The application loads the dataset and displays a preview.
3. Important numerical features are selected for analysis.
4. The Isolation Forest algorithm is trained on the selected features.
5. Each record is classified as either **Normal** or **Anomaly**.
6. The results are displayed using tables and visualizations.
7. Detected anomalies can be downloaded as a CSV file.

### Concepts Used

- Data Preprocessing
- Feature Selection
- Unsupervised Machine Learning
- Anomaly Detection
- Data Visualization

## Why Isolation Forest?

Isolation Forest is an unsupervised machine learning algorithm used for anomaly detection. 
It works by isolating observations instead of profiling normal data. Anomalies are easier to isolate because they are few and different from the majority of the data.
Since most real-world network datasets do not have labeled anomalies, Isolation Forest is a suitable choice for this project.

## Installation

1. Clone the repository
```bash
git clone https://github.com/ripunjoy-kumar-pandey/Network-Anomaly-Detector.git
```
2. Go to the project directory 
```bash
cd Network-Anomaly-Detector
```
3. Install the required dependencies
```bash
pip install -r requirements.txt
```

## Running the application 
Start the Streamlit application using:
```bash
streamlit run app.py
```

## Application Screenshots

### Home Page
Upload a network traffic dataset and start the analysis.
![Home](assets/Home_page.png)

### Histogram
Histogram of a selected numerical feature for exploratory data analysis.
![Histogram](assets/Histogram.png)

### Box Plot
The box plot helps identify the distribution of numerical features and highlights potential outliers in the dataset. Since anomalies often appear as outliers, this visualization provides a useful overview before running the anomaly detection model.
![Box plot](assets/Box_plot.png)

### Prediction Results
Summary of detected anomalies along with downloadable results.
![Prediction Result](assets/Prediction.png)

## Future Improvements

- Add support for multiple anomaly detection algorithms.
- Allow users to compare results using different anomaly detection algorithms.
- Improve preprocessing for different datasets.
- Add more interactive visualizations.
- Improve the user interface.

## Author

**Ripunjoy Kumar Pandey**

GitHub:
https://github.com/ripunjoy-kumar-pandey
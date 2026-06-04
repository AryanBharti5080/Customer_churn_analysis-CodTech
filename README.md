# Customer Churn Prediction

## Overview
This project predicts whether a telecom customer is likely to churn based on customer information and subscription details. It implements a machine learning classification model to identify customers at risk of leaving the company.

## Objective
The goal is to build a predictive model that can identify customers with a high probability of churning, enabling proactive retention strategies. This is a **binary classification problem** where:
- **Churn = Yes** → Customer leaves company
- **Churn = No** → Customer stays with company

## Dataset
- **File**: `data/Telco_data.csv`
- **Key Statistics**: ~26% churn rate, 74% retention rate
- **Features**: Customer demographics, subscription details, account information, and billing behavior

## Project Structure
```
Customer-Churn-Prediction/
├── app/
│   └── app.py                 # Streamlit web application for predictions
├── data/
│   └── Telco_data.csv         # Input dataset
├── model/
│   ├── churn_model.pkl        # Trained ML model
│   ├── scaler.pkl             # Feature scaler
│   └── feature_columns.pkl    # Feature column names
├── notebook/
│   └── (analysis notebooks)
├── customer_churn.ipynb       # Main analysis and modeling notebook
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── .gitignore                 # Git ignore rules
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup
1. Clone the repository:
```bash
git clone https://github.com/AryanBharti5080/Customer_churn_analysis-CodTech.git
cd Customer_churn_analysis-CodTech
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run the Web Application
```bash
streamlit run app/app.py
```
The application will open at `http://localhost:8501` where you can input customer details and get churn predictions.

### Run the Analysis Notebook
Open `customer_churn.ipynb` in Jupyter Notebook or JupyterLab to view the exploratory data analysis, model training, and evaluation.

## Model Details
- **Algorithm**: (Classification model - check notebook for specific algorithm)
- **Features**: Customer demographics, tenure, contract type, services, and billing information
- **Preprocessing**: Feature scaling and encoding of categorical variables

## Key Findings
- Approximately 26% of customers have churned
- 74% of customers remained with the company
- Model identifies key churn indicators from customer data

## Technologies Used
- **Data Processing**: Pandas, NumPy
- **Machine Learning**: Scikit-learn
- **Visualization**: Matplotlib, Seaborn
- **Web Application**: Streamlit
- **Notebook**: Jupyter

## License
This project is part of the CodTech internship program.

## Author
Aryan Bharti

## Contact
GitHub: [AryanBharti5080](https://github.com/AryanBharti5080)

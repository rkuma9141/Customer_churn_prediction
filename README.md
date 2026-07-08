# Customer Churn Prediction

## 📌 Project Overview
Customer Churn Prediction is a Machine Learning project that predicts whether a customer is likely to leave a company (churn) or continue using its services. This helps businesses identify at-risk customers and take actions to improve customer retention.

---

## 🎯 Objective
The main objective of this project is to:
- Predict customer churn using machine learning.
- Analyze customer behavior and important features.
- Help businesses reduce customer loss.
- Improve customer retention strategies.

---

## 📂 Dataset
- Dataset: Customer Churn Dataset
- Source: Kaggle
- Features:
  - CustomerID
  - Gender
  - SeniorCitizen
  - Partner
  - Dependents
  - Tenure
  - PhoneService
  - MultipleLines
  - InternetService
  - OnlineSecurity
  - OnlineBackup
  - DeviceProtection
  - TechSupport
  - StreamingTV
  - StreamingMovies
  - Contract
  - PaperlessBilling
  - PaymentMethod
  - MonthlyCharges
  - TotalCharges
  - Churn (Target Variable)

---

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook

---

## 📊 Exploratory Data Analysis (EDA)

The following analyses were performed:
- Missing Value Analysis
- Data Cleaning
- Feature Engineering
- Correlation Analysis
- Count Plots
- Histograms
- Box Plots
- Heatmap
- Churn Distribution

---

## ⚙️ Data Preprocessing

- Removed missing values
- Label Encoding
- One-Hot Encoding
- Feature Scaling
- Train-Test Split

---

## 🤖 Machine Learning Models

The following models were trained and compared:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- K-Nearest Neighbors
- Support Vector Machine
- Naive Bayes
- XGBoost (Optional)

---

## 📈 Model Evaluation

Evaluation metrics used:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix
- ROC-AUC Score

---

## 🚀 Project Workflow

1. Import Libraries
2. Load Dataset
3. Data Cleaning
4. Exploratory Data Analysis
5. Feature Engineering
6. Data Preprocessing
7. Model Training
8. Model Evaluation
9. Model Selection
10. Save Best Model

---

## 📁 Project Structure

```
Customer-Churn-Prediction/
│
├── data/
│   └── customer_churn.csv
│
├── notebook/
│   └── Customer_Churn.ipynb
│
├── model/
│   └── churn_model.pkl
│
├── app.py
├── requirements.txt
├── README.md
└── images/
```

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/your-username/Customer-Churn-Prediction.git
```

Move to project folder

```bash
cd Customer-Churn-Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the project

```bash
python app.py
```

---

## 📊 Results

- Successfully predicted customer churn.
- Compared multiple machine learning models.
- Selected the best-performing model based on evaluation metrics.
- Achieved high prediction accuracy for identifying customers likely to churn.

---

## 💡 Future Improvements

- Deploy using Streamlit or Flask.
- Hyperparameter tuning.
- Cross-validation.
- Add Explainable AI (SHAP/LIME).
- Integrate with a real-time customer database.

---

## 👨‍💻 Author

**Raviranjan Kumar**

B.Tech (Computer Science and Engineering)

Machine Learning | Data Science | Python Developer

---

## ⭐ If you like this project, give it a Star on GitHub!

# 🏡 House Price Prediction using Machine Learning

## 📌 Project Overview

House prices are influenced by several factors such as area, number of bedrooms, bathrooms, parking spaces, furnishing status, and location preferences. Predicting house prices accurately helps buyers, sellers, and real estate agencies make informed decisions.

This project applies Machine Learning techniques to predict residential house prices using multiple regression algorithms. Different models are trained, evaluated, and compared to identify the best-performing model.

---

## 🎯 Objective

The objective of this project is to develop an accurate and reliable machine learning model capable of predicting house prices based on various housing features.

---

## 📂 Dataset

**Dataset Name:** Housing Dataset

### Features

* Area
* Bedrooms
* Bathrooms
* Stories
* Main Road
* Guest Room
* Basement
* Hot Water Heating
* Air Conditioning
* Parking
* Preferred Area
* Furnishing Status

**Target Variable**

* House Price

---

## 🛠 Technologies Used

* Python
* Jupyter Notebook
* NumPy
* Pandas
* Matplotlib
* Scikit-learn
* Joblib

---

## 📊 Exploratory Data Analysis

The following analyses were performed:

* Data Inspection
* Missing Value Check
* Duplicate Removal
* Statistical Summary
* Correlation Analysis
* Distribution Analysis
* Scatter Plots
* Feature Importance Visualization

Generated visualizations include:

* Correlation Heatmap
* Price Distribution
* Area vs Price
* Actual vs Predicted
* Residual Plot
* Feature Importance
* Error Distribution

---

## ⚙ Data Preprocessing

The dataset was preprocessed using the following steps:

* Handling categorical variables using One-Hot Encoding
* Feature Scaling using StandardScaler
* Feature Selection
* Train-Test Split (80:20)

---

## 🤖 Machine Learning Models

The following regression models were implemented:

* Linear Regression
* Decision Tree Regressor
* Random Forest Regressor
* Gradient Boosting Regressor

Hyperparameter tuning was performed using GridSearchCV.

---

## 📈 Model Performance

| Model                 | MAE         | RMSE          | R² Score   |
| --------------------- | ----------- | ------------- | ---------- |
| Linear Regression     | -           | -             | -          |
| Decision Tree         | -           | -             | -          |
| Random Forest         | -           | -             | -          |
| **Gradient Boosting** | **960,579** | **1,299,761** | **0.6658** |

**Best Performing Model:** Gradient Boosting Regressor

---

## 💾 Model Saving

The trained model and scaler were saved using Joblib for future predictions.

* best_house_price_model.pkl
* scaler.pkl

---

## 📁 Project Structure

```
HousePrice_Prediction

├── data/
├── notebooks/
├── charts/
├── models/
├── screenshots/
├── requirements.txt
├── README.md
└── report.pdf
```

---

## 🚀 Future Improvements

* Deploy using Streamlit
* Add Location API
* Improve Feature Engineering
* Integrate Deep Learning Models
* Build REST API using Flask
* Cloud Deployment

---

## 📚 Learning Outcomes

Through this project, I learned:

* Data Cleaning
* Feature Engineering
* Exploratory Data Analysis
* Regression Algorithms
* Hyperparameter Tuning
* Model Evaluation
* Model Serialization
* Machine Learning Workflow

---

🚀 Live Demo (Optional)
Run locally using:

streamlit run app.py

## 👨‍💻 Author

**Ajai Kumar**

AI and Data Science Intern

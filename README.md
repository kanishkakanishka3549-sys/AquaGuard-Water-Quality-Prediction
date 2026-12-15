# 💧 AquaGuard – AI-Based Water Quality Prediction System

## 📌 Project Overview
AquaGuard is a Machine Learning-based water quality prediction system designed to predict whether water is potable or not potable based on different water quality parameters.

## 🎯 Objectives
- Analyze water quality parameters.
- Predict water potability using Machine Learning.
- Compare multiple ML algorithms.
- Provide predictions through an interactive web application.

## 🧠 Machine Learning Algorithms
1. Logistic Regression
2. Decision Tree
3. Random Forest
4. XGBoost

## 📊 Dataset
Water Potability Dataset containing water quality parameters such as:
- pH
- Hardness
- Solids
- Chloramines
- Sulfate
- Conductivity
- Organic Carbon
- Trihalomethanes
- Turbidity

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Streamlit
- Matplotlib
- Seaborn

## 🌐 Web Application
The project includes an interactive Streamlit application where users can enter water quality values and receive an ML-based prediction.

## 🚀 How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

Keep the following model files in the same folder as app.py:
- aquaguard_model.pkl
- aquaguard_scaler.pkl
- aquaguard_features.pkl
- aquaguard_model_name.pkl

## ⚠️ Disclaimer
This project is developed for academic and educational purposes only. Predictions do not certify drinking water safety. Laboratory testing and applicable water-quality standards are necessary for actual safety

🌍 Life Expectancy Prediction using Machine Learning

This project focuses on predicting the life expectancy of a country based on multiple socio-economic and health-related factors. I developed a complete machine learning pipeline starting from data cleaning, preprocessing, feature engineering, baseline modeling, model improvement, and hyperparameter tuning using Grid Search Cross-Validation.

📌 Project Overview

The objective of this project is to build a highly accurate prediction model for estimating the life expectancy of different countries. The dataset contained mixed numerical and categorical features such as GDP, schooling, infant mortality, population health parameters, and government expenditure.

To ensure strong model performance, the project follows a structured ML workflow — starting with data cleaning and progressing towards optimization and evaluation.

🗂️ Data Cleaning & Preprocessing

The raw dataset required significant preprocessing. I performed:

✔ Handling missing (null) values
✔ Removing 2–3 columns with very low correlation
✔ Outlier detection and treatment
✔ Standardizing numerical features
✔ Encoding categorical data (Label Encoding / One-Hot Encoding)
✔ Creating additional meaningful features using domain intuition

These steps improved model learning and stability.

🔍 Feature Engineering

To enhance prediction performance, I included several engineered features such as:

GDP per capita adjustments

Health investment ratios

Life expectancy trend indicators

Feature importance analysis helped identify the top factors influencing the final predictions.

🤖 Model Building
1️⃣ Linear Regression (Baseline Model)

Served as the initial benchmark. Accuracy was decent, but not optimal.

2️⃣ Random Forest Regressor

Given the non-linear interactions between features, Random Forest performed significantly better than Linear Regression, producing higher accuracy and lower error.

3️⃣ Grid Search Cross Validation (Optimized Model)

I used GridSearchCV to tune Hyperparameters like:

Number of estimators

Max depth

Min samples split

Min samples leaf

This process generated the best-performing model with the highest accuracy scores.

📈 Model Evaluation

The models were evaluated using:

MAE

RMSE

R² Score

The optimized Random Forest delivered the best results and generalized well on test data.

🚀 Key Highlights

✔ End-to-end ML pipeline
✔ Data cleaning, preprocessing & feature engineering
✔ Baseline Linear Regression model
✔ Improved Random Forest Regressor
✔ Hyperparameter tuning with Grid Search CV
✔ Highly accurate final model
✔ Easy-to-extend for future deployment


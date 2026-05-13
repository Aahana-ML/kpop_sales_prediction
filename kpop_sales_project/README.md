# 🌸 K-Pop Album Sales Prediction and Analysis 🎧✨

Machine Learning project focused on analyzing and predicting K-pop physical album sales using ensemble learning techniques.

---

## 💿 Project Overview

This project explores the relationship between:

- artist popularity
- entertainment agencies
- generation
- chart rankings
- artist type

and their impact on yearly K-pop retail album sales.

The project includes:
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Multiple Regression Models
- Hyperparameter Tuning
- Cross Validation
- Pipeline Implementation
- Deployment Preparation

---

## 📊 Dataset Collection

The dataset was manually collected and structured using:

- Circle Chart yearly retail album rankings
- publicly available K-pop sales records

Additional features such as:
- agency
- artist generation
- artist type
- gender

were manually researched and added to improve analysis quality.

---

## 🤖 Models Used

The following Machine Learning models were implemented and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor

---

## 🚀 Best Model Performance

| Model | Test MAE |
|---|---|
| Linear Regression | 207,367 |
| Decision Tree | 96,842 |
| Random Forest | 45,504 |
| XGBoost | 40,398 |

XGBoost achieved the best predictive performance after hyperparameter tuning using GridSearchCV and 5-Fold Cross Validation.

---

## 🌙 Key Insights

- Boy groups dominated physical album sales within the dataset.
- 2023 showed a major peak in retail album sales.
- Rank was the most influential feature for prediction.
- Ensemble learning methods significantly outperformed Linear Regression.

---

## ⚠️ Limitations

K-pop album sales are heavily influenced by:
- fandom behavior
- comeback timing
- photocard culture
- fan-sign events
- viral popularity spikes

Many of these factors are difficult to fully capture numerically.

Additionally, the dataset size is relatively small, which limits the model’s ability to perfectly predict extreme blockbuster album sales.

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Streamlit

---

## 🎀 Deployment

The final XGBoost pipeline was serialized using Joblib and integrated into a Streamlit web application for interactive predictions.

---

## 📁 Project Structure

```text
kpop-sales-project/

├── app.py
├── xgb_pipeline.pkl
├── requirements.txt
├── README.md
├── Kpop_Sales_Analysis.ipynb


✨ Future Improvements

Possible future extensions include:

integrating Spotify/YouTube metrics
expanding dataset size
time-series forecasting
recommendation systems
deep learning approaches


💖 Author
Machine Learning project focused on combining data science with entertainment industry analysis.
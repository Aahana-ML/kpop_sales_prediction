import streamlit as st
import pandas as pd
import joblib
from xgboost import XGBRegressor
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

# Load model
model = joblib.load("kpop_sales_project/xgb_pipeline.pkl")

# Title
st.title("🌸 K-Pop Album Sales Predictor")

st.write(
    "Predict yearly K-pop album sales using Machine Learning."
)

# User Inputs

artist = st.text_input(
    "Artist Name",
    "BTS"
)

album = st.text_input(
    "Album Name",
    "Proof"
)

agency = st.selectbox(
    "Agency",
    [
        "HYBE",
        "SM",
        "JYP",
        "YG",
        "Pledis/HYBE",
        "Starship",
        "Cube",
        "HYBE/Belift",
        "WakeOne",
        "KQ",
        "INB/100"

    ]
)

gender = st.selectbox(
    "Gender",
    [
        "Male",
        "Female"
    ]
)

artist_type = st.selectbox(
    "Artist Type",
    [
        "boy_group",
        "girl_group",
        "solo"
    ]
)

rank = st.slider(
    "Rank",
    1,
    50,
    1
)

generation = st.selectbox(
    "Generation",
    [
        2,
        3,
        4,
        5
    ]
)

year = st.slider(
    "Year",
    2020,
    2025,
    2023
)

# Prediction Button

if st.button("Predict Sales"):

    new_data = pd.DataFrame({
        "artist": [artist],
        "album": [album],
        "agency": [agency],
        "gender": [gender],
        "artist_type": [artist_type],
        "rank": [rank],
        "generation": [generation],
        "year": [year]
    })

    prediction = model.predict(new_data)

    st.success(
        f"Predicted Sales: {int(prediction[0]):,}"
    )








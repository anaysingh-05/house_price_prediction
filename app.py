import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "house_price_model_simple.pkl"

st.set_page_config(
    page_title="House Price Prediction",
    layout="centered"
)

st.title("House Price Prediction")
st.write("Enter the house details below to estimate its sale price.")

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

with st.form("prediction_form"):

    overall_qual = st.slider(
        "Overall Quality (1–10)",
        1, 10, 6
    )

    gr_liv_area = st.number_input(
        "Above-ground Living Area (sq ft)",
        min_value=300,
        max_value=6000,
        value=1500
    )

    total_bsmt_sf = st.number_input(
        "Total Basement Area (sq ft)",
        min_value=0,
        max_value=4000,
        value=800
    )

    second_flr_sf = st.number_input(
        "Second Floor Area (sq ft)",
        min_value=0,
        max_value=3000,
        value=0
    )

    bsmt_fin_sf1 = st.number_input(
        "Finished Basement Area (sq ft)",
        min_value=0,
        max_value=3000,
        value=400
    )

    first_flr_sf = st.number_input(
        "First Floor Area (sq ft)",
        min_value=300,
        max_value=4000,
        value=1000
    )

    lot_area = st.number_input(
        "Lot Area (sq ft)",
        min_value=1000,
        max_value=100000,
        value=8000
    )

    garage_area = st.number_input(
        "Garage Area (sq ft)",
        min_value=0,
        max_value=1500,
        value=400
    )

    submitted = st.form_submit_button("Predict House Price")

if submitted:

    input_data = pd.DataFrame([{
        "OverallQual": overall_qual,
        "GrLivArea": gr_liv_area,
        "TotalBsmtSF": total_bsmt_sf,
        "2ndFlrSF": second_flr_sf,
        "BsmtFinSF1": bsmt_fin_sf1,
        "1stFlrSF": first_flr_sf,
        "LotArea": lot_area,
        "GarageArea": garage_area
    }])

    prediction = model.predict(input_data)[0]

    st.success(
        f"Estimated House Price: ${prediction:,.2f}"
    )

    st.caption(
        "Estimate based on historical Ames, Iowa housing data."
    )

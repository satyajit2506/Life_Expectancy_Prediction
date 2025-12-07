import streamlit as st
import pandas as pd
import joblib
from PIL import Image

# ==============================
# 🎯 Load the Trained Model
# ==============================
model = joblib.load("life_expectancy_model.pkl")

# ==============================
# 🌆 App Configuration
# ==============================
st.set_page_config(
    page_title="🌍 Life Expectancy Prediction App",
    layout="wide",
    page_icon="🌿"
)

# ==============================
# 🌄 Background Image & Styling
# ==============================
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1504384308090-c894fdcc538d");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

[data-testid="stHeader"] {
    background: rgba(0, 0, 0, 0);
}

[data-testid="stSidebar"] {
    background-color: rgba(255, 255, 255, 0.8);
}

h1, h2, h3 {
    color: #1E3A8A !important;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# ==============================
# 🧠 App Title
# ==============================
st.title("🌍 Global Life Expectancy Prediction")
st.markdown("### Predict life expectancy based on health, education, and economic indicators.")
st.write("Provide details below and get an estimated life expectancy in years.")

# ==============================
# 📥 User Input Section
# ==============================
st.sidebar.header("🔧 Input Parameters")

# Sidebar inputs
status = st.sidebar.selectbox("Country Status", ("Developing", "Developed"))
year = st.sidebar.slider("Year", 2000, 2025, 2015)
adult_mortality = st.sidebar.slider("Adult Mortality", 0, 700, 150)
infant_deaths = st.sidebar.slider("Infant Deaths", 0, 300, 10)
alcohol = st.sidebar.slider("Alcohol Consumption (per capita)", 0.0, 20.0, 5.0)
exp = st.sidebar.slider("Percentage Expenditure", 0.0, 20000.0, 1000.0)
hepatitis_b = st.sidebar.slider("Hepatitis B (%)", 0, 100, 90)
bmi = st.sidebar.slider("Average BMI", 10.0, 50.0, 25.0)
under_five = st.sidebar.slider("Under-Five Deaths", 0, 250, 10)
polio = st.sidebar.slider("Polio Immunization (%)", 0, 100, 90)
total_exp = st.sidebar.slider("Total Expenditure (% of GDP)", 0.0, 20.0, 6.0)
diphtheria = st.sidebar.slider("Diphtheria (%)", 0, 100, 85)
hiv = st.sidebar.slider("HIV/AIDS (%)", 0.0, 50.0, 0.5)
gdp = st.sidebar.number_input("GDP per capita", min_value=0.0, max_value=100000.0, value=5000.0)
thin1 = st.sidebar.slider("Thinness (1-19 years)", 0.0, 30.0, 4.0)
thin5 = st.sidebar.slider("Thinness (5-9 years)", 0.0, 30.0, 4.0)
income = st.sidebar.slider("Income Composition of Resources", 0.0, 1.0, 0.7)
schooling = st.sidebar.slider("Schooling (years)", 0.0, 20.0, 14.0)

# ==============================
# 📊 Convert Inputs to DataFrame
# ==============================
input_data = pd.DataFrame({
    "Year": [year],
    "Status": [1 if status == "Developed" else 0],
    "Adult Mortality": [adult_mortality],
    "infant deaths": [infant_deaths],
    "Alcohol": [alcohol],
    "percentage expenditure": [exp],
    "Hepatitis B": [hepatitis_b],
    " BMI ": [bmi],
    "under-five deaths ": [under_five],
    "Polio": [polio],
    "Total expenditure": [total_exp],
    "Diphtheria ": [diphtheria],
    " HIV/AIDS": [hiv],
    "GDP": [gdp],
    " thinness  1-19 years": [thin1],
    " thinness 5-9 years": [thin5],
    "Income composition of resources": [income],
    "Schooling": [schooling]
})

# ==============================
# 🚀 Prediction Button
# ==============================
if st.button("🔍 Predict Life Expectancy"):
    prediction = model.predict(input_data)
    st.markdown("---")
    st.success(f"🌿 **Predicted Life Expectancy:** {round(prediction[0], 2)} years")
    st.markdown("---")
    st.balloons()

# ==============================
# 📘 Footer
# ==============================
st.markdown("""
---
💡 **About this app:**  
This model uses Random Forest Regressor trained on WHO Life Expectancy data.  
It predicts expected life span based on economic, medical, and social indicators.  
Created by Satyajit
""")

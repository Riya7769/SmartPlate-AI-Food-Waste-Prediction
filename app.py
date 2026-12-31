import streamlit as st
import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

st.set_page_config(page_title="SmartPlate | Food Waste Assistant", page_icon="🍽️", layout="wide")

@st.cache_resource
def load_model():
    data = pd.read_csv("food_waste_demo_data.csv")
    features = ["prepared_meals", "expected_customers", "day_type", "special_event"]
    X = data[features]
    y = data["surplus_meals"]
    prep = ColumnTransformer(
        transformers=[
            ("category", OneHotEncoder(handle_unknown="ignore"), ["day_type", "special_event"])
        ],
        remainder="passthrough"
    )
    model = Pipeline([
        ("preprocessor", prep),
        ("regressor", RandomForestRegressor(n_estimators=160, random_state=42, min_samples_leaf=2))
    ])
    model.fit(X, y)
    return model

model = load_model()

st.title("🍽️ SmartPlate")
st.subheader("AI-Based Food Waste Prediction and Donation Assistant")
st.write("Estimate possible surplus meals, plan better, and reduce avoidable food waste.")
st.info("Demo note: This prototype is trained on an illustrative synthetic dataset, not real canteen or restaurant records. Predictions are estimates and should be checked against actual demand.")

with st.sidebar:
    st.header("About SmartPlate")
    st.write("Supports **SDG 12: Responsible Consumption and Production**.")
    st.write("Designed for college canteens, restaurants, hostels, and community kitchens.")
    st.caption("Prototype created for an AI capstone project.")

left, right = st.columns([1, 1])
with left:
    st.markdown("### Enter food-planning details")
    prepared = st.number_input("Meals prepared", min_value=1, max_value=5000, value=250, step=10)
    customers = st.number_input("Expected customers", min_value=0, max_value=5000, value=200, step=10)
    day = st.selectbox("Day type", ["Weekday", "Weekend"])
    event = st.selectbox("Special event or holiday?", ["No", "Yes"])
    predict = st.button("Predict surplus food", type="primary", use_container_width=True)

with right:
    st.markdown("### Why this matters")
    st.write("Preparing food closer to expected demand can save money, resources, water, energy, and labour.")
    st.write("If safe surplus remains, providers can contact verified local food-relief organisations and follow applicable food-safety guidance.")

if predict:
    sample = pd.DataFrame([{
        "prepared_meals": prepared,
        "expected_customers": customers,
        "day_type": day,
        "special_event": event
    }])
    predicted = float(model.predict(sample)[0])
    predicted = max(0.0, min(float(prepared), predicted))
    predicted = round(predicted, 1)
    kg = round(predicted * 0.35, 1)  # illustrative average portion weight
    st.markdown("---")
    st.markdown("### Prediction result")
    c1, c2, c3 = st.columns(3)
    c1.metric("Estimated surplus meals", f"{predicted:.0f}")
    c2.metric("Estimated food weight", f"{kg:.1f} kg")
    c3.metric("Estimated meals used", f"{max(0, prepared-predicted):.0f}")
    if predicted < 5:
        st.success("The estimated surplus is low. Continue monitoring actual demand.")
    elif predicted < 30:
        st.warning("Some surplus may remain. Consider preparing smaller batches next time.")
    else:
        st.error("A higher surplus is predicted. Review preparation quantities and plan safe redistribution if food remains.")
    st.markdown("#### Suggested actions")
    st.write("1. Compare this estimate with actual meals served at the end of the day.")
    st.write("2. Adjust the next day's preparation quantity based on recorded demand.")
    st.write("3. If surplus food remains, donate only food that has been safely handled and is suitable for consumption. Coordinate with a verified local organisation.")
    st.caption("The 0.35 kg per meal conversion is an illustrative assumption for this demo, not a measured value.")

st.markdown("---")
st.markdown("### How the prototype works")
st.write("A Random Forest Regression model learns patterns from the included demo dataset. It uses meals prepared, expected customers, day type, and event status to estimate surplus meals. The model is trained when the app starts.")
st.caption("This is an educational prototype, not a food-safety certification tool or a guarantee of demand.")

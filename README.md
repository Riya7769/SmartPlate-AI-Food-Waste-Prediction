# SmartPlate – AI-Based Food Waste Prediction and Donation Assistant

## SDG
SDG 12: Responsible Consumption and Production.

## Problem
Food providers can prepare more meals than are needed. This prototype estimates possible surplus so providers can plan more carefully and consider safe redistribution.

## Features
- Input meals prepared and expected customers.
- Select weekday/weekend and special-event status.
- Random Forest regression estimates surplus meals.
- Displays an illustrative food-weight estimate and practical suggestions.
- Includes a clearly labelled demo dataset.

## Technology stack
Python, Streamlit, Pandas, NumPy, scikit-learn.

## Important data note
`food_waste_demo_data.csv` is synthetic illustrative data generated for this educational prototype. It is not collected from real restaurants or canteens. Model predictions are demonstrations and should not be treated as verified forecasts.

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Start the app:
   `streamlit run app.py`
5. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Suggested screenshots for the report
Capture:
1. The SmartPlate home screen.
2. The input form with sample values.
3. The prediction result after clicking “Predict surplus food”.
4. The suggested actions section.

Do not use mock screenshots as proof. Capture the running app on your own computer.

## Future improvements
## Project Screenshots

![SmartPlate Screenshot 1](Screenshot%202026-12-31%20121543.png)

![SmartPlate Screenshot 2](Screenshot%202026-12-31%20121909.png)
- Train and validate the model with real, consented canteen data.
- Add daily demand history and seasonal factors.
- Add a verified NGO/contact directory and donation scheduling.
- Add user accounts, multilingual support, and a mobile-friendly interface.
- Evaluate prediction error using a separate real-world test dataset.

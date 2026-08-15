import os
from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler

# --- App Header ---
st.set_page_config(page_title='Diabetes Prediction', layout='wide', page_icon='⚕️')

_STYLE = """
<style>
  .block-container{max-width:1100px;padding:2rem 2rem;}
  .stSidebar .sidebar-content{padding-top:1rem}
</style>
"""
st.markdown(_STYLE, unsafe_allow_html=True)

st.title('Diabetes Prediction & Analysis')
st.markdown('Predict diabetes risk from common medical metrics using a Random Forest model. Adjust the inputs in the sidebar and view a concise result here.')


@st.cache_resource
def get_model():
    # load dataset relative to the app file (works when running locally)
    base = Path(__file__).parent
    csv_path = base / 'diabetes.csv'
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found at: {csv_path}. Put 'diabetes.csv' next to app.py")

    df = pd.read_csv(csv_path)
    X = df.drop('Outcome', axis=1)
    y = df['Outcome']
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_scaled, y)
    return model, scaler, X.columns


def user_input_features():
    st.sidebar.header('Patient Data Input')
    preg = st.sidebar.number_input('Pregnancies', 0, 20, 1)
    glucose = st.sidebar.slider('Glucose', 0, 200, 120)
    bp = st.sidebar.slider('Blood Pressure', 0, 140, 70)
    skin = st.sidebar.slider('Skin Thickness', 0, 100, 20)
    insulin = st.sidebar.slider('Insulin', 0, 900, 80)
    bmi = st.sidebar.number_input('BMI', 0.0, 70.0, 25.0)
    dpf = st.sidebar.number_input('Diabetes Pedigree Function', 0.0, 3.0, 0.5)
    age = st.sidebar.slider('Age', 21, 100, 33)
    data = {
        'Pregnancies': preg,
        'Glucose': glucose,
        'BloodPressure': bp,
        'SkinThickness': skin,
        'Insulin': insulin,
        'BMI': bmi,
        'DiabetesPedigreeFunction': dpf,
        'Age': age,
    }
    return pd.DataFrame(data, index=[0])


def main():
    try:
        rf_model, scaler, feature_names = get_model()
    except Exception as e:
        st.error(e)
        return

    input_df = user_input_features()

    # Prediction
    scaled_input = scaler.transform(input_df)
    prediction = rf_model.predict(scaled_input)[0]
    proba = rf_model.predict_proba(scaled_input)[0][1]  # probability of diabetes

    # Layout: Summary row + details
    summary_col, viz_col = st.columns([1, 1])

    with summary_col:
        st.subheader('Prediction')
        if prediction == 1:
            st.error('Diabetes Detected')
        else:
            st.success('No Diabetes')

        st.metric('Diabetes Probability', f"{proba*100:.1f}%")
        st.progress(proba)

        st.write('---')
        st.subheader('Input Summary')
        # display key inputs in a tidy vertical table
        st.table(input_df.T.rename(columns={0: 'Value'}))

    with viz_col:
        st.subheader('Feature Importance')
        feat_imp = pd.Series(rf_model.feature_importances_, index=feature_names).sort_values(ascending=True)
        st.bar_chart(feat_imp)

        st.write('---')
        st.subheader('Notes')
        st.markdown('- Model: Random Forest (n=100)\n- Inputs are scaled using StandardScaler\n- Keep `diabetes.csv` in the same folder as `app.py`')


if __name__ == '__main__':
    main()
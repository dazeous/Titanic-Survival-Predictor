import requests
import streamlit as st
import os

img_box = st.container(width=800, border=False, horizontal_alignment='center')
with img_box:
    st.title('Titanic Survival Predictor', text_alignment='center')
    st.image('titanic.jpg', width='stretch')

    gender = st.selectbox('Choose your gender', ['male', 'female'])
    age = st.number_input('Enter your age', min_value=1, max_value=100)
    pclass = st.selectbox('Choose your passenger class', [1, 2, 3])
    predict_btn = st.button('Predict', key='predict-btn', width=200)

    if predict_btn:
        passenger = {
            'gender': gender,
            'age': age,
            'pclass': pclass
        }
        backend_url = os.getenv("BACKEND_URL", "http://127.0.0.1:8000").rstrip("/")
        if not backend_url.startswith(("http://", "https://")):
            backend_url = f"https://{backend_url}"
        response = requests.post(url=f"{backend_url}/predict", json=passenger, timeout=30)
        if response.status_code == 200:
            data = response.json()
            probability = data['probability']
            if data['prediction']:
                st.markdown(f':green[You will survive 😌, probability: {probability}]', text_alignment='center')
            else:
                st.markdown(f':red[You will not survive 💀, probability: {probability}]', text_alignment='center')
        else:
            st.error('An error occurred.')

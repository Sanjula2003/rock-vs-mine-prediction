import streamlit as st
import pickle
import numpy as np
import base64
import time

# Page Config
st.set_page_config(
    page_title="Rock vs Mine Detector",
    page_icon="🌊",
    layout="wide"
)

# Load Model
model = pickle.load(open('trained_model.sav', 'rb'))

# Background Styling
page_bg = """
<style>
[data-testid="stAppViewContainer"]{
background: linear-gradient(to bottom,#001f3f,#003366,#001122);
color:white;
}

.big-title{
text-align:center;
font-size:45px;
font-weight:bold;
color:#00d4ff;
}

.result-box{
padding:20px;
border-radius:15px;
text-align:center;
font-size:28px;
font-weight:bold;
}

.safe{
background-color:#006400;
}

.danger{
background-color:#8B0000;
}

.stButton>button{
width:100%;
background:#00aaff;
color:white;
border-radius:12px;
height:55px;
font-size:18px;
font-weight:bold;
}
</style>
"""

st.markdown(page_bg, unsafe_allow_html=True)

# Title
st.markdown('<p class="big-title">🌊 Submarine Sonar Detection System 🚢</p>', unsafe_allow_html=True)

st.write("Enter sonar signal values to detect whether the object is Rock or Mine.")

# Input Section
inputs = []

cols = st.columns(4)

for i in range(60):
    with cols[i % 4]:
        value = st.number_input(f"Signal {i+1}", min_value=0.0, max_value=1.0, value=0.0)
        inputs.append(value)

# Prediction
if st.button("🔍 Scan Object"):

    input_array = np.asarray(inputs).reshape(1, -1)

    with st.spinner("Submarine sonar scanning..."):
        time.sleep(2)

    prediction = model.predict(input_array)

    if prediction[0] == 'M':

        st.markdown("""
        <div class="result-box danger">
        🚨 MINE DETECTED 🚨<br>
        💥 SUBMARINE DESTROYED 💥
        </div>
        """, unsafe_allow_html=True)

        st.image("explosion.gif")

    else:

        st.markdown("""
        <div class="result-box safe">
        ✅ SAFE OBJECT DETECTED<br>
        🪨 ROCK FOUND
        </div>
        """, unsafe_allow_html=True)

        st.image("submarine.gif")
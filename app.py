import streamlit as st
import numpy as np
import pickle

# ---- PAGE CONFIG ----
st.set_page_config(page_title=" Student Major Project Domain Predictor", layout="wide")

# ---- LOAD FILES ----
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# ---- DOMAIN MAP ----
domain_map = {
    0: "Additive Manufacturing",
    1: "Design (Machine Design)",
    2: "Industrial Engineering",
    3: "Mechatronics",
    4: "Production & Manufacturing",
    5: "Robotics & Automation",
    6: "Sustainable & Renewable Energy",
    7: "Thermal & Fluid"
}

# ---- GRADE MAP ----
grade_map = {
    "AA": 10, "AB": 9, "BB": 8,
    "BC": 7, "CC": 6, "CD": 5, "DD": 4
}

# ---- TITLE ----
st.markdown("<h1 style='text-align:center;'>🎓 Student Domain Predictor</h1>", unsafe_allow_html=True)

st.markdown("### Enter Your Details 👇")

# ---- SUBJECT GRADES ----
st.subheader("📚 Subject Grades")

col1, col2, col3 = st.columns(3)

with col1:
    math = grade_map[st.selectbox("Mathematics", grade_map.keys())]
    som = grade_map[st.selectbox("Strength of Materials", grade_map.keys())]
    thermo = grade_map[st.selectbox("Thermodynamics", grade_map.keys())]
    machine = grade_map[st.selectbox("Machine Design", grade_map.keys())]

with col2:
    em = grade_map[st.selectbox("Engineering Mechanics", grade_map.keys())]
    material = grade_map[st.selectbox("Material Science", grade_map.keys())]
    fluid = grade_map[st.selectbox("Fluid Mechanics", grade_map.keys())]
    tom = grade_map[st.selectbox("Theory of Machines", grade_map.keys())]

with col3:
    heat = grade_map[st.selectbox("Heat Transfer", grade_map.keys())]
    mfg = grade_map[st.selectbox("Manufacturing Processes", grade_map.keys())]
    cadcam = grade_map[st.selectbox("CAD/CAM", grade_map.keys())]
    ic = grade_map[st.selectbox("IC Engines", grade_map.keys())]

# ---- MORE SUBJECTS ----
col4, col5 = st.columns(2)

with col4:
    rac = grade_map[st.selectbox("Refrigeration & AC", grade_map.keys())]
    ie = grade_map[st.selectbox("Industrial Engineering", grade_map.keys())]

with col5:
    mech = grade_map[st.selectbox("Mechatronics & Control", grade_map.keys())]
    re = grade_map[st.selectbox("Renewable Energy", grade_map.keys())]

# ---- OTHER DETAILS ----
st.subheader("🎯 Skills & Profile")

col6, col7, col8 = st.columns(3)

with col6:
    cgpa = st.slider("CGPA", 0.0, 10.0, 7.0)
    programming = st.slider("Programming Skill", 0.0, 10.0, 5.0)
    cad_skill = st.slider("CAD Skill", 0.0, 10.0, 5.0)

with col7:
    fea = st.slider("FEA Software Skill", 0.0, 10.0, 5.0)
    workshop = st.slider("Workshop Experience", 0, 10, 5)
    interest = st.slider("Interest Level", 0, 10, 5)

with col8:
    minors = 1 if st.selectbox("Minors in Domain", ["Yes", "No"]) == "Yes" else 0
    honours = 1 if st.selectbox("Honours in Domain", ["Yes", "No"]) == "Yes" else 0
    internship = 1 if st.selectbox("Internship", ["Yes", "No"]) == "Yes" else 0

# ---- INPUT ARRAY ----
inputs = [
    math, em, som, material, thermo, fluid, heat, mfg,
    machine, tom, cadcam, ic, rac, ie, mech, re,
    cgpa, minors, honours, internship,
    programming, cad_skill, fea, workshop, interest
]

# ---- PREDICTION ----
st.markdown("---")

if st.button("🚀 Predict Project Domain", use_container_width=True):

    try:
        data = np.array([inputs])
        data = scaler.transform(data)

        pred = model.predict(data)[0]
        result = domain_map.get(pred, "Unknown")

        st.markdown(f"""
        <div style="background:#020617;padding:30px;border-radius:15px;text-align:center">
            <h2 style="color:white;">🎯 Predicted  Project Domain</h2>
            <h1 style="color:#22c55e;">{result}</h1>
        </div>
        """, unsafe_allow_html=True)

    except Exception as e:
        st.error(f"⚠️ Error: {e}")

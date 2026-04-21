import streamlit as st
import pickle
import numpy as np

# ---- LOAD ----
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
le = pickle.load(open("label_encoder.pkl", "rb"))

st.set_page_config(page_title="AI Domain Predictor", layout="wide")

# ---- STYLE ----
st.markdown("""
<style>
h1 {text-align:center; color:#22c55e;}
.section {
    background:#1e293b;
    padding:15px;
    border-radius:10px;
    margin-bottom:10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🎓 AI Student Project Domain Predictor")

# ---- YES/NO ----
def yes_no(label):
    return 1 if st.selectbox(label, ["No", "Yes"]) == "Yes" else 0

# ---- LAYOUT ----
col1, col2, col3 = st.columns(3)

# ---- CORE ----
with col1:
    st.markdown('<div class="section">📚 Core Subjects</div>', unsafe_allow_html=True)
    m1 = st.number_input("Mathematics", 0.0, 10.0)
    m2 = st.number_input("Engineering Mechanics", 0.0, 10.0)
    m3 = st.number_input("Strength of Materials", 0.0, 10.0)
    m4 = st.number_input("Material Science", 0.0, 10.0)
    m5 = st.number_input("Machine Design", 0.0, 10.0)
    m6 = st.number_input("Theory of Machines", 0.0, 10.0)

# ---- THERMAL ----
with col2:
    st.markdown('<div class="section">🔥 Thermal & Fluids</div>', unsafe_allow_html=True)
    t1 = st.number_input("Thermodynamics", 0.0, 10.0)
    t2 = st.number_input("Fluid Mechanics", 0.0, 10.0)
    t3 = st.number_input("Heat Transfer", 0.0, 10.0)
    t4 = st.number_input("IC Engines", 0.0, 10.0)
    t5 = st.number_input("Refrigeration & AC", 0.0, 10.0)
    t6 = st.number_input("Renewable Energy", 0.0, 10.0)

# ---- DESIGN & SKILLS ----
with col3:
    st.markdown('<div class="section">⚙️ Design & Skills</div>', unsafe_allow_html=True)
    d1 = st.number_input("Manufacturing Processes", 0.0, 10.0)
    d2 = st.number_input("CAD/CAM", 0.0, 10.0)
    d3 = st.number_input("Industrial Engineering", 0.0, 10.0)
    d4 = st.number_input("Mechatronics & Control", 0.0, 10.0)
    d5 = st.number_input("Programming", 0.0, 10.0)
    d6 = st.number_input("CAD Skill", 0.0, 10.0)
    d7 = st.number_input("FEA Software", 0.0, 10.0)

# ---- EXTRA ----
st.markdown("### 📊 Additional Info")

col4, col5 = st.columns(2)

with col4:
    cgpa = st.number_input("CGPA", 0.0, 10.0)
    workshop = st.number_input("Workshop Experience (0–5)", 0, 5)
    interest = st.number_input("Interest Score", 0, 10)

with col5:
    minors = yes_no("Minors in Domain")
    honours = yes_no("Honours in Domain")
    intern = yes_no("Internship in Domain")

# ---- FINAL ORDER (EXACT MATCH) ----
inputs = [
    m1, m2, m3, m4,
    t1, t2, t3,
    d1,
    m5, m6,
    d2,
    t4, t5,
    d3, d4,
    t6,
    cgpa,
    minors, honours, intern,
    d5, d6, d7,
    workshop,
    interest
]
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
data = np.array([inputs])
st.markdown("---")

if st.button("🚀 Predict Domain", use_container_width=True):

    try:
        # 🔹 inputs → array
        data = np.array([inputs])

        # 🔹 scaling
        data = scaler.transform(data)

        # 🔹 prediction (number)
        pred = model.predict(data)[0]

        # 🔥 number → domain name
        result = domain_map.get(pred, "Unknown")

        # 🔹 show result
        st.markdown(f"""
        <div style="background:#020617;padding:30px;border-radius:15px;text-align:center">
            <h2 style="color:white;">🎯 Predicted Domain</h2>
            <h1 style="color:#22c55e;">{result}</h1>
        </div>
        """, unsafe_allow_html=True)

    except Exception as e:
        st.error(f"⚠️ Error: {e}")
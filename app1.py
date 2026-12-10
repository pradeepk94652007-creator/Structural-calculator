import streamlit as st
import numpy as np
import pandas as pd

st.title("Structural Calculator")
tab1, tab2, tab3, tab4 = st.tabs(["Beam (UDL)", "Axial Stress", "Cantilever", "Mohr Circle"])

with tab1:
    w = st.number_input("UDL w (kN/m)", value=10.0)
    L = st.number_input("Span L (m)", value=6.0)
    b = st.number_input("Width b (mm)", value=250.0)
    d = st.number_input("Depth d (mm)", value=500.0)

    M = w * L**2 / 8
    I = b * d**3 / 12
    stress = M * 1e6 * (d / 2) / I

    st.write("Max moment =", round(M, 2), "kN-m")
    st.write("Bending stress =", round(stress, 2), "N/mm2")

    x = np.linspace(0, L, 100)
    df = pd.DataFrame({"x": x, "BM": w * x * (L - x) / 2})
    st.line_chart(df, x="x", y="BM")

with tab2:
    P = st.number_input("Load P (kN)", value=100.0)
    A = st.number_input("Area A (mm2)", value=500.0)
    Lm = st.number_input("Length L (mm)", value=2000.0)
    E = st.number_input("E (N/mm2)", value=200000.0)

    s = P * 1000 / A
    st.write("Stress =", round(s, 2), "N/mm2")
    st.write("Strain =", s / E)
    st.write("Elongation =", round(s / E * Lm, 2), "mm")

with tab3:
    P3 = st.number_input("Point load P at free end (kN)", value=20.0)
    w3 = st.number_input("UDL w (kN/m)", value=5.0)
    L3 = st.number_input("Length L (m)", value=3.0)

    V_max = P3 + w3 * L3
    M_max = P3 * L3 + w3 * L3**2 / 2

    st.write("Max shear force =", round(V_max, 2), "kN")
    st.write("Max bending moment =", round(M_max, 2), "kN-m")

    x3 = np.linspace(0, L3, 100)
    V = P3 + w3 * (L3 - x3)
    M3 = P3 * (L3 - x3) + w3 * (L3 - x3)**2 / 2

    st.write("Shear Force Diagram")
    st.line_chart(pd.DataFrame({"x": x3, "SF": V}), x="x", y="SF")
    st.write("Bending Moment Diagram")
    st.line_chart(pd.DataFrame({"x": x3, "BM": M3}), x="x", y="BM")

with tab4:
    sx = st.number_input("Normal stress sigma x (N/mm2)", value=80.0)
    sy = st.number_input("Normal stress sigma y (N/mm2)", value=20.0)
    txy = st.number_input("Shear stress tau xy (N/mm2)", value=30.0)

    avg = (sx + sy) / 2
    R = np.sqrt(((sx - sy) / 2)**2 + txy**2)
    s1 = avg + R
    s2 = avg - R
    theta = 0.5 * np.degrees(np.arctan2(2 * txy, sx - sy))

    st.write("Major principal stress =", round(s1, 2), "N/mm2")
    st.write("Minor principal stress =", round(s2, 2), "N/mm2")
    st.write("Max shear stress =", round(R, 2), "N/mm2")
    st.write("Principal plane angle =", round(theta, 2), "degrees")

    a = np.linspace(0, 2 * np.pi, 200)
    circle = pd.DataFrame({"sigma": avg + R * np.cos(a), "tau": R * np.sin(a)})
    st.scatter_chart(circle, x="sigma", y="tau")
import streamlit as st

st.title("Electrical Calculator")

voltage = st.number_input("Voltage (V)", value=230.0)

resistance = st.number_input(
    "Resistance (Ω)", value=50.0, min_value=0.01
)

current = voltage / resistance
power = voltage * current

st.metric("Current", f"{current:.2f} A")
st.metric("Power", f"{power:.2f} W")
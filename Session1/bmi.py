import streamlit as st
st.title("🥰BMI Calculator")
st.text_input("Enter your name")
col1,col2=st.columns(2)
height_cm=col1.number_input("Height")
weight_kg=col2.number_input("Weight")
col1,col2,col3=st.columns(3)
Cal=col2.button("Calculate BMI")

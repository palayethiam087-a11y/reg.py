import streamlit as st
import pandas as pd
df=pd.read_csv("etudiant.csv")
st.write(df)
xb=pd.read_csv("recementGEOM.csv")
if st.button("recementGEOM.csv"):
    st.write(xb)
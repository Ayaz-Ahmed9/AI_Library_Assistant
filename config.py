import streamlit as st

OPENROUTER_API_KEY = st.secrets["OPENROUTER_API_KEY"]

print("Key Length:", len(OPENROUTER_API_KEY))
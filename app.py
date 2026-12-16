import random
import streamlit as st

st.set_page_config(
    page_title="The Awesome Number Generator",
    page_icon="🎲",
)

st.title("🎲 The Awesome Number Generator")
st.write("Click the button below to generate a random number between 1 and 10.")

if st.button("Generate Random Number", type="primary"):
  number = random.randint(1, 10)
  st.success(f"Your awesome number is: **{number}**")
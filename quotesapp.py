
import streamlit as st
import random

st.title("🌟 Motivational Quotes App")

name = st.text_input("Enter your name:")

quotes = [
    "Believe in yourself!",
    "Never give up on your dreams!",
    "Dream big and work hard!",
    "Your only limit is your mind!",
    "Every day is a fresh start!",
    "Stay positive and keep moving!",
    "Success comes with patience and hard work!"
]

if st.button("Generate Quote"):
    if name:
        st.write("Hello,", name, "!")
        st.subheader("Your Motivational Quote:")
        st.success(random.choice(quotes))
    else:
        st.warning("Please enter your name first!")

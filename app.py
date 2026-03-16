import streamlit as st
from textblob import TextBlob

# 1. Website Title
st.title("AI Emotion Reader 🧠")

# Description
st.write("Type a customer review below, and the AI will analyze its sentiment.")

# 2. User Input Box
user_input = st.text_input("Enter Customer Review:")

# 3. Analyze Button
if st.button("Analyze Sentiment"):

    if user_input:
        analysis = TextBlob(user_input)

        # 4. Sentiment Logic
        if analysis.sentiment.polarity > 0.1:
            st.success("Result: Positive 😊 (The customer is happy)")

        elif analysis.sentiment.polarity < -0.1:
            st.error("Result: Negative 😡 (The customer is angry)")

        else:
            st.warning("Result: Neutral 😐 (The customer is okay)")

    else:
        st.write("Please enter some text first.")
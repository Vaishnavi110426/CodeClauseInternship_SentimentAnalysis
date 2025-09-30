import streamlit as st
from textblob import TextBlob


st.set_page_config(page_title="Sentiment Analysis Tool", page_icon="💬", layout="centered")
st.title("💬 Sentiment Analysis Tool")
st.write("Enter a sentence or review below and find out if it's Positive, Negative, or Neutral.")


user_input = st.text_area("✍️ Enter text here:")

if st.button("Analyze Sentiment"):
    if user_input.strip() != "":
        blob = TextBlob(user_input)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity

      
        if polarity > 0:
            sentiment = "Positive 😀"
        elif polarity < 0:
            sentiment = "Negative 😞"
        else:
            sentiment = "Neutral 😐"

       
        st.subheader("📊 Results")
        st.write(f"**Sentiment:** {sentiment}")
        st.write(f"**Polarity:** {polarity:.2f}")
        st.write(f"**Subjectivity:** {subjectivity:.2f}")
    else:
        st.warning("⚠️ Please enter some text before analyzing.")

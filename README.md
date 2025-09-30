💬 Sentiment Analysis Tool

A simple NLP-based sentiment analysis tool built with Python, TextBlob, and Streamlit.
It analyzes user-provided text (reviews, feedback, or sentences) and classifies them as Positive, Negative, or Neutral.

🚀 Features

Analyze sentiment of any text input

Classify into Positive 😀, Negative 😞, or Neutral 😐

Display Polarity (range: -1 to +1)

Display Subjectivity (range: 0 to 1)

Streamlit web app for interactive UI

🛠️ Tech Stack

Python 3.8+

TextBlob
 – for sentiment analysis

Streamlit
 – for the web interface

📂 Project Structure
sentiment_analysis_Task1/
│── app.py                # Streamlit web app
│── sentiment_analysis.py  # CLI version
│── requirements.txt       # Dependencies
│── .gitignore
│── README.md

⚙️ Installation & Setup

Clone the repo

git clone https://github.com/Vaishnavi110426/sentiment-analysis-tool.git
cd sentiment-analysis-tool


Create virtual environment (optional but recommended)

python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Mac/Linux


Install dependencies

pip install -r requirements.txt
python -m textblob.download_corpora


Run the Streamlit app

python -m streamlit run app.py


Open browser → http://localhost:8501

🎯 Example Outputs

"I love this product!" → Positive 😀

"This is the worst movie ever." → Negative 😞

"It’s okay, not too good or bad." → Neutral 😐

📖 What I Learned

Basics of Sentiment Analysis

Text preprocessing & NLP fundamentals

Using pre-trained models for faster implementation

Creating an interactive UI with Streamlit

Support multiple languages

Deploy on Streamlit Cloud / Render / Hugging Face Spaces

👩‍💻 Author

Built with ❤️ by Pragathi Vaishnavi

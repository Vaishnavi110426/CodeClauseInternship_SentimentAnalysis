from textblob import TextBlob

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity   # range [-1, 1]
    subjectivity = blob.sentiment.subjectivity  # range [0, 1]

    # Classify sentiment
    if polarity > 0:
        sentiment = "Positive 😀"
    elif polarity < 0:
        sentiment = "Negative 😞"
    else:
        sentiment = "Neutral 😐"

    return {
        "text": text,
        "sentiment": sentiment,
        "polarity": polarity,
        "subjectivity": subjectivity
    }

if __name__ == "__main__":
    print("🔎 Sentiment Analysis Tool (TextBlob)")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter text: ")
        if user_input.lower() == "exit":
            print("Goodbye 👋")
            break

        result = analyze_sentiment(user_input)
        print(f"\nText: {result['text']}")
        print(f"Sentiment: {result['sentiment']}")
        print(f"Polarity: {result['polarity']:.2f}")
        print(f"Subjectivity: {result['subjectivity']:.2f}\n")

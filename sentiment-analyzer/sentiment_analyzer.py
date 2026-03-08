# Sentiment Analyzer
# An AI/ML project that analyzes emotions in text
# Author: Aditya Jha

from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()
def analyze_with_textblob(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "polarity": round(polarity, 3),
        "subjectivity": round(subjectivity, 3)
    }

def analyze_with_vader(text):
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']

    if compound >= 0.05:
        sentiment = "Positive"
    elif compound <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "positive": round(scores['pos'], 3),
        "negative": round(scores['neg'], 3),
        "neutral": round(scores['neu'], 3),
        "compound": round(compound, 3)
    }
def display_results(text, tb, vader):
    print("\n" + "="*60)
    print(f"Text: {text[:60]}{'...' if len(text) > 60 else ''}")
    print("="*60)

    print("\nTextBlob Analysis:")
    print(f"   Sentiment   : {tb['sentiment']}")
    print(f"   Polarity    : {tb['polarity']} (-1=negative, +1=positive)")
    print(f"   Subjectivity: {tb['subjectivity']} (0=factual, 1=opinionated)")

    print("\nVADER Analysis:")
    print(f"   Sentiment   : {vader['sentiment']}")
    print(f"   Positive    : {vader['positive']}")
    print(f"   Negative    : {vader['negative']}")
    print(f"   Neutral     : {vader['neutral']}")
    print(f"   Compound    : {vader['compound']}")
    print("="*60)

def main():
    print("Welcome to Sentiment Analyzer!")
    print("Powered by TextBlob and VADER\n")

    sample_texts = [
        "I absolutely love this! It's amazing!",
        "This is the worst experience ever. Terrible!",
        "The weather today is okay. Nothing special.",
        "I can't believe how bad this service was!",
        "This is the best thing I've seen this year!"
    ]

    print("Running sample analysis...\n")
    for text in sample_texts:
        tb = analyze_with_textblob(text)
        vader = analyze_with_vader(text)
        display_results(text, tb, vader)

    print("\n\nInteractive Mode!")
    print("Type your own text to analyze.")
    print("Type 'quit' to exit.\n")

    while True:
        text = input("Enter text: ").strip()
        if text.lower() == 'quit':
            print("Goodbye!")
            break
        if not text:
            continue
        tb = analyze_with_textblob(text)
        vader = analyze_with_vader(text)
        display_results(text, tb, vader)

if __name__ == "__main__":
    main()

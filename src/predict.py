import joblib
from preprocess import clean_text
import sys

# Load model & vectorizer
model = joblib.load("spam_classifier.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

def predict_email(text: str):
    clean = clean_text(text)
    vec = vectorizer.transform([clean])
    prediction = model.predict(vec)[0]
    return prediction

if __name__ == "__main__":
    if len(sys.argv) > 1:
        email = " ".join(sys.argv[1:])
        result = predict_email(email)
        print(f"Input: {email}")
        print(f"Prediction: {result}")
    else:
        print("Usage: python src/predict.py 'Your email text here'")

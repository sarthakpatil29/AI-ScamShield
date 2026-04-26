import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# 🧪 Sample dataset (you can expand later)
data = {
    "url": [
        "http://login-secure-paypal.com",
        "https://google.com",
        "http://free-money-win-now.xyz",
        "https://amazon.com",
        "http://verify-bank-account-update.com",
        "https://github.com"
    ],
    "label": [1, 0, 1, 0, 1, 0]  # 1 = phishing, 0 = safe
}

df = pd.DataFrame(data)

# 🔤 Convert URLs into features
vectorizer = CountVectorizer(analyzer="char", ngram_range=(3,5))
X = vectorizer.fit_transform(df["url"])
y = df["label"]

# 🧠 Train model
model = RandomForestClassifier()
model.fit(X, y)

def predict_url(url):
    x = vectorizer.transform([url])
    prediction = model.predict(x)[0]
    probability = model.predict_proba(x)[0][prediction]

    return {
        "prediction": "PHISHING" if prediction == 1 else "SAFE",
        "confidence": round(float(probability) * 100, 2)
    }
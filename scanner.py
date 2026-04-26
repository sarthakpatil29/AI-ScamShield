import requests
from ml_model import predict_url
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def scan_website(url):
    reasons = []
    score = 100

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    try:
        response = requests.get(url, timeout=5)
        html = response.text.lower()
        soup = BeautifulSoup(html, "html.parser")

        # 🔐 HTTPS check
        if parsed.scheme != "https":
            reasons.append("No HTTPS encryption")
            score -= 20

        # 🌐 Suspicious TLD check
        bad_tlds = [".xyz", ".top", ".club", ".click", ".online"]
        if any(domain.endswith(tld) for tld in bad_tlds):
            reasons.append("Suspicious domain extension")
            score -= 15

        # ⚠️ Login form detection
        if "<form" in html and "password" in html:
            reasons.append("Login form detected (possible phishing)")
            score -= 25

        # 🚨 Scam keywords (weighted)
        critical = ["account suspended", "verify immediately", "security alert"]
        warning = ["urgent", "update now", "win", "free", "limited offer"]

        for word in critical:
            if word in html:
                reasons.append(f"CRITICAL: {word}")
                score -= 20

        for word in warning:
            if word in html:
                reasons.append(f"Warning keyword: {word}")
                score -= 10

        # 🌐 Excess links check
        links = soup.find_all("a")
        if len(links) > 120:
            reasons.append("Too many links (fake landing page pattern)")
            score -= 10

        # 🤖 ML model prediction
        ml_result = predict_url(url)
        reasons.append(
            f"ML Prediction: {ml_result['prediction']} "
            f"({ml_result['confidence']}% confidence)"
        )

        # Optional ML impact on score
        if ml_result["prediction"] == "PHISHING":
            score -= 20

    except:
        reasons.append("Website unreachable / blocked")
        score -= 40

    # 🎯 Risk classification (NEW)
    if score >= 85:
        label = "LOW RISK"
    elif score >= 60:
        label = "MEDIUM RISK"
    elif score >= 40:
        label = "HIGH RISK"
    else:
        label = "CRITICAL THREAT"

    return {
        "url": url,
        "score": max(score, 0),
        "label": label,
        "reasons": reasons
    }
from flask import Flask, request, render_template, jsonify
from scanner import scan_website

app = Flask(__name__)

# 🖥️ UI ROUTE (your website interface)
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    history = []

    if request.method == "POST":
        url = request.form.get("url")
        if url:
            result = scan_website(url)

    return render_template("index.html", result=result)


# 🔌 API ROUTE (for Chrome extension)
@app.route("/api/scan")
def api_scan():
    url = request.args.get("url")
    if not url:
        return jsonify({"error": "No URL provided"})

    result = scan_website(url)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
// Get current URL
let url = window.location.href;

// Send URL to backend (Flask API)
fetch("http://127.0.0.1:5000/api/scan?url=" + encodeURIComponent(url))
.then(res => res.json())
.then(data => {

    if (data.label === "CRITICAL THREAT") {
        alert("🚨 SCAM WARNING: This website may be dangerous!");
    }

    if (data.label === "HIGH RISK") {
        alert("⚠️ Suspicious website detected!");
    }

});
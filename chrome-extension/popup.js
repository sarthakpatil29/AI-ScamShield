document.addEventListener("DOMContentLoaded", function () {

    const btn = document.getElementById("scanBtn");
    const status = document.getElementById("status");

    btn.addEventListener("click", async () => {

        status.innerText = "Scanning...";

        try {
            let [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

            let url = tab.url;

            fetch("http://127.0.0.1:5000/api/scan?url=" + encodeURIComponent(url))
                .then(res => res.json())
                .then(data => {

                    status.innerHTML = `
                        <b>Result:</b> ${data.label}<br>
                        <b>Score:</b> ${data.score}<br>
                        <b>URL:</b> ${data.url}
                    `;
                })
                .catch(err => {
                    status.innerText = "Backend not reachable";
                });

        } catch (e) {
            status.innerText = "Error getting tab URL";
        }
    });
});
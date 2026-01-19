const scanBtn = document.getElementById("scanBtn");
const pathInput = document.getElementById("pathInput");
const statusText = document.getElementById("status");
const progressBar = document.getElementById("progress");

scanBtn.addEventListener("click", async () => {
    const path = pathInput.value.trim();
    if (!path) {
        statusText.innerHTML = "❌ Enter folder path";
        return;
    }

    statusText.innerHTML = "Scanning...";
    progressBar.style.width = "30%";

    const response = await fetch("http://127.0.0.1:5000/scan", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({path: path})
    });

    const data = await response.json();

    if (data.status === "error") {
        statusText.innerHTML = "❌ " + data.message;
        progressBar.style.width = "0%";
        return;
    }

    progressBar.style.width = "100%";

    if (data.infected_files.length > 0) {
        statusText.innerHTML =
            `⚠ Malware Found in ${data.infected_files.length} files`;
    } else {
        statusText.innerHTML =
            `✅ Scan Completed (Checked ${data.total_files} files) <br> No malware found`;
    }
});

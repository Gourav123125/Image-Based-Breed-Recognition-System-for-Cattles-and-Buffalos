const fileInput = document.getElementById("fileInput");
const preview = document.getElementById("preview");
const predictBtn = document.getElementById("predictBtn");
const resultText = document.getElementById("resultText");
const barsDiv = document.getElementById("bars");

let selectedFile = null;

fileInput.addEventListener("change", () => {
    selectedFile = fileInput.files[0];

    if (selectedFile) {
        preview.src = URL.createObjectURL(selectedFile);
        preview.classList.remove("hidden");
        predictBtn.disabled = false;
    }
});

predictBtn.addEventListener("click", async () => {
    const formData = new FormData();
    formData.append("file", selectedFile);

    resultText.innerHTML = "⏳ Predicting...";
    barsDiv.innerHTML = "";

    const response = await fetch("/predict", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    // MAIN RESULT
    resultText.innerHTML = `
        <b>${data.breed}</b><br>
        Confidence: ${data.confidence}%
    `;

    // OPTIONAL: If backend sends top predictions
    if (data.all_predictions) {
        data.all_predictions.forEach(item => {
            barsDiv.innerHTML += `
                <div class="bar-container">
                    <p>${item.label} (${item.value}%)</p>
                    <div class="bar">
                        <div class="fill" style="width:${item.value}%"></div>
                    </div>
                </div>
            `;
        });
    }
});
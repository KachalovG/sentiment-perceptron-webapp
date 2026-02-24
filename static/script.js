const button = document.getElementById("analyzeBtn");
const textarea = document.getElementById("reviewInput");
const resultDiv = document.getElementById("result");

const trainingBtn = document.getElementById("trainingBtn");
const trainingDiv = document.getElementById("trainingInfo");

button.addEventListener("click", async () => {
    const text = textarea.value.trim();

    if (!text) {
        alert("Введите текст!");
        return;
    }

    const response = await fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: text })
    });

    const data = await response.json();

    resultDiv.classList.remove("hidden");
    resultDiv.textContent = "Результат: " + data.label;

    void document.body.offsetWidth; // принудительный reflow

    if (data.prediction === 1) {
        createWave("rgba(46,204,113,0.8)");
    } else {
        createWave("rgba(231,76,60,0.8)");
    }
});

trainingBtn.addEventListener("click", async () => {

    const isHidden = trainingDiv.classList.contains("hidden");

    if (isHidden) {
        const response = await fetch("/training-info");
        const data = await response.json();

        trainingDiv.textContent =
            "Ошибки по эпохам: " + data.errors_per_epoch.join(", ");

        trainingDiv.classList.remove("hidden");
        trainingBtn.textContent = "Скрыть обучение";
    } else {
        trainingDiv.classList.add("hidden");
        trainingBtn.textContent = "Показать обучение";
    }
});

function createWave(color) {
    const wave = document.createElement("div");
    wave.classList.add("color-wave");
    wave.style.background = `radial-gradient(circle, ${color} 0%, transparent 70%)`;

    document.body.appendChild(wave);

    setTimeout(() => {
        wave.remove();
    }, 1000);
}
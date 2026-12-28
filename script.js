const form = document.querySelector("#predict-form");
const submit = document.querySelector("#submit");
const emptyState = document.querySelector("#empty-state");
const resultBox = document.querySelector("#result");
const errorBox = document.querySelector("#error");

fetch("/api/metadata")
  .then(r => r.json())
  .then(data => {
    document.querySelector("#rows").innerHTML = `${data.dataset_rows} <small>synthetic rows</small>`;
    document.querySelector("#model-name").textContent = data.model;
  })
  .catch(() => document.querySelector("#model-name").textContent = "Model metadata unavailable.");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.classList.add("hidden");
  resultBox.classList.add("hidden");
  submit.disabled = true;
  submit.textContent = "Estimating…";
  const payload = {
    drug_a: document.querySelector("#drug_a").value,
    drug_b: document.querySelector("#drug_b").value,
    cell_line: document.querySelector("#cell_line").value,
    dose_a: Number(document.querySelector("#dose_a").value),
    dose_b: Number(document.querySelector("#dose_b").value)
  };
  try {
    const response = await fetch("/api/predict", {
      method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Prediction failed.");
    emptyState.classList.add("hidden");
    resultBox.classList.remove("hidden");
    document.querySelector("#score").textContent = data.synergy_score;
    document.querySelector("#interpretation").textContent = data.interpretation;
    document.querySelector("#warning").textContent = data.warning;
    const normalized = Math.max(0, Math.min(100, (data.synergy_score + 100) / 2));
    document.querySelector("#meter-fill").style.width = `${normalized}%`;
  } catch (err) {
    errorBox.textContent = err.message;
    errorBox.classList.remove("hidden");
  } finally {
    submit.disabled = false;
    submit.innerHTML = 'Estimate interaction <span>↗</span>';
  }
});

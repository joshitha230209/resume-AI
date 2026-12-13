const form = document.getElementById("analyze-form");
const fileInput = document.getElementById("resume-file");
const resumeText = document.getElementById("resume-text");
const jobDescription = document.getElementById("job-description");
const errorMessage = document.getElementById("error-message");
const results = document.getElementById("results");
const submitButton = document.getElementById("submit-button");

function fillList(elementId, items, emptyText) {
  const list = document.getElementById(elementId);
  list.innerHTML = "";
  const values = items.length ? items : [emptyText];
  values.forEach(value => {
    const li = document.createElement("li");
    li.textContent = value;
    list.appendChild(li);
  });
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorMessage.textContent = "";
  results.classList.add("hidden");

  const data = new FormData();
  data.append("resume_text", resumeText.value);
  data.append("job_description", jobDescription.value);
  if (fileInput.files[0]) data.append("resume_file", fileInput.files[0]);

  submitButton.disabled = true;
  submitButton.textContent = "Analyzing...";

  try {
    const response = await fetch("/analyze", { method: "POST", body: data });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Unable to analyze the resume.");

    document.getElementById("score").textContent = `${result.score}%`;
    document.getElementById("score-caption").textContent =
      `${result.matched_skills.length} of ${result.job_skills.length} listed job skills matched`;
    fillList("matched-list", result.matched_skills, "No matching skills detected.");
    fillList("missing-list", result.missing_skills, "No missing skills detected from the built-in list.");
    fillList("suggestion-list", result.suggestions, "No suggestions available.");
    document.getElementById("result-note").textContent = result.note;
    results.classList.remove("hidden");
    results.scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (error) {
    errorMessage.textContent = error.message;
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = "Analyze Resume";
  }
});

// When a TXT file is selected, preview its content in the text area.
fileInput.addEventListener("change", async () => {
  const file = fileInput.files[0];
  if (!file) return;
  if (!file.name.toLowerCase().endsWith(".txt")) {
    errorMessage.textContent = "Please select a .txt file.";
    fileInput.value = "";
    return;
  }
  try {
    resumeText.value = await file.text();
    errorMessage.textContent = "";
  } catch {
    errorMessage.textContent = "Could not read this file. Please paste the resume text instead.";
  }
});

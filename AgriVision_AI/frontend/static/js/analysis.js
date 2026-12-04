
const imageInput = document.getElementById("leafImage");
const preview = document.getElementById("preview");
const analyzeBtn = document.getElementById("analyzeBtn");
const result = document.getElementById("result");
const cropInput = document.getElementById("crop");
const chooseImageBtn = document.getElementById("chooseImageBtn");
const fileName = document.getElementById("fileName");

let selectedFile = null;
let previewUrl = null;

const MAX_FILE_SIZE = 10 * 1024 * 1024;

const ALLOWED_TYPES = [
    "image/jpeg",
    "image/png",
    "image/webp"
];

// --------------------------------------------------
// SAFE HTML
// --------------------------------------------------

function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => {
        const entities = {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        };

        return entities[character];
    });
}

// --------------------------------------------------
// FORMAT HELPERS
// --------------------------------------------------

function formatConfidence(value) {
    const number = Number(value);

    if (!Number.isFinite(number)) {
        return "N/A";
    }

    return `${number.toFixed(2)}%`;
}

function formatLabel(value) {
    return String(value ?? "")
        .replace(/_/g, " ")
        .replace(/\s+/g, " ")
        .trim();
}

function renderList(items, emptyMessage) {
    if (!Array.isArray(items) || items.length === 0) {
        return `<p class="recovery-empty">${escapeHTML(emptyMessage)}</p>`;
    }

    return `
        <ul class="recovery-list">
            ${items.map(item => `
                <li>${escapeHTML(item)}</li>
            `).join("")}
        </ul>
    `;
}

// --------------------------------------------------
// IMAGE PICKER
// --------------------------------------------------

chooseImageBtn.addEventListener("click", () => {
    imageInput.click();
});

// --------------------------------------------------
// IMAGE PREVIEW
// --------------------------------------------------

imageInput.addEventListener("change", () => {
    const file = imageInput.files[0];

    if (!file) return;

    if (!ALLOWED_TYPES.includes(file.type)) {
        alert("Please select a JPG, PNG or WEBP image.");
        imageInput.value = "";
        selectedFile = null;
        return;
    }

    if (file.size > MAX_FILE_SIZE) {
        alert("Image must be smaller than 10 MB.");
        imageInput.value = "";
        selectedFile = null;
        return;
    }

    selectedFile = file;

    if (previewUrl) {
        URL.revokeObjectURL(previewUrl);
    }

    previewUrl = URL.createObjectURL(file);

    preview.src = previewUrl;
    preview.style.display = "block";

    fileName.textContent = `Selected file: ${file.name}`;

    result.style.display = "none";
    result.innerHTML = "";
});

// --------------------------------------------------
// RECOVERY PRIORITY
// --------------------------------------------------

function getPriorityStyle(priority) {
    const value = String(priority || "Moderate").toLowerCase();

    if (value.includes("urgent") || value.includes("high")) {
        return {
            label: "Urgent attention",
            background: "#fff0ed",
            color: "#bd4938",
            border: "#f3c9c1"
        };
    }

    if (value.includes("low")) {
        return {
            label: "Low priority",
            background: "#edf8f0",
            color: "#267447",
            border: "#cce8d3"
        };
    }

    return {
        label: "Moderate attention",
        background: "#fff7e9",
        color: "#a36b17",
        border: "#f0dfb9"
    };
}

// --------------------------------------------------
// RECOVERY ADVISOR
// --------------------------------------------------

function renderRecoveryAdvisor(advice) {

    if (!advice || advice.available !== true) {
        return `
            <section class="recovery-panel">
                <div class="recovery-heading">
                    <span class="recovery-eyebrow">PLANT CARE INTELLIGENCE</span>
                    <h2>Recovery Advisor</h2>
                </div>

                <p class="recovery-empty">
                    Recovery recommendations are currently unavailable.
                    Please consult a local agricultural expert.
                </p>
            </section>
        `;
    }

    const priority = getPriorityStyle(advice.priority);

    return `
        <section class="recovery-panel">

            <div class="recovery-top">
                <div>
                    <span class="recovery-eyebrow">
                        PLANT CARE INTELLIGENCE
                    </span>

                    <h2>Recovery Advisor</h2>

                    <p>Disease-specific guidance for your plant.</p>
                </div>

                <span
                    class="priority-badge"
                    style="
                        background:${priority.background};
                        color:${priority.color};
                        border:1px solid ${priority.border};
                    "
                >
                    ${escapeHTML(priority.label)}
                </span>
            </div>

            <div class="recovery-summary">
                <span class="recovery-section-label">
                    DISEASE OVERVIEW
                </span>

                <p>${escapeHTML(advice.summary || "Review the plant-care guidance below.")}</p>
            </div>

            <div class="recovery-grid">

                <article class="recovery-card immediate-card">
                    <span class="recovery-card-icon">✦</span>
                    <h3>Immediate Actions</h3>
                    ${renderList(advice.immediate_actions, "No immediate actions available.")}
                </article>

                <article class="recovery-card">
                    <span class="recovery-card-icon">⌕</span>
                    <h3>Symptoms</h3>
                    ${renderList(advice.symptoms, "No symptom information available.")}
                </article>

                <article class="recovery-card">
                    <span class="recovery-card-icon">◎</span>
                    <h3>Possible Causes</h3>
                    ${renderList(advice.possible_causes, "No cause information available.")}
                </article>

                <article class="recovery-card prevention-card">
                    <span class="recovery-card-icon">✧</span>
                    <h3>Prevention Strategy</h3>
                    ${renderList(advice.prevention, "No prevention information available.")}
                </article>

            </div>

            ${
                advice.expert_note
                    ? `
                        <div class="expert-note">
                            <strong>Expert Note</strong>
                            <p>${escapeHTML(advice.expert_note)}</p>
                        </div>
                    `
                    : ""
            }

            ${
                advice.disclaimer
                    ? `
                        <p class="recovery-disclaimer">
                            ${escapeHTML(advice.disclaimer)}
                        </p>
                    `
                    : ""
            }

        </section>
    `;
}

// --------------------------------------------------
// GRAD-CAM IMAGE SOURCE
// --------------------------------------------------

function getGradcamImageSource(value) {

    if (typeof value !== "string" || !value.trim()) {
        return null;
    }

    const imageValue = value.trim();

    // Support an existing data URL.
    if (imageValue.startsWith("data:image/")) {
        return imageValue;
    }

    // Backend currently returns Base64 PNG strings.
    return `data:image/png;base64,${imageValue}`;
}

// --------------------------------------------------
// EXPLAINABLE AI - GRAD-CAM
// --------------------------------------------------

function renderGradCAM(gradcam) {

    if (!gradcam || gradcam.available !== true) {

        return `
            <section class="gradcam-panel">
                <div class="gradcam-heading">
                    <span class="recovery-eyebrow">EXPLAINABLE ARTIFICIAL INTELLIGENCE</span>
                    <h2>AI Visual Explanation</h2>
                </div>

                <p class="recovery-empty">
                    Grad-CAM visualization is currently unavailable.
                    ${escapeHTML(gradcam?.error || "Please try another image.")}
                </p>
            </section>
        `;
    }

    const heatmap = getGradcamImageSource(gradcam.heatmap);
    const overlay = getGradcamImageSource(gradcam.overlay);

    if (!heatmap || !overlay) {
        return `
            <section class="gradcam-panel">
                <h2>AI Visual Explanation</h2>
                <p class="recovery-empty">
                    Grad-CAM data was returned, but its image data is missing.
                </p>
            </section>
        `;
    }

    return `
        <section class="gradcam-panel">

            <div class="gradcam-heading">
                <span class="recovery-eyebrow">
                    EXPLAINABLE ARTIFICIAL INTELLIGENCE
                </span>

                <h2>Understand Why AI Made This Prediction</h2>

                <p>
                    Grad-CAM highlights image regions that influenced
                    the model's selected classification.
                </p>
            </div>

            <div class="gradcam-grid">

                <article class="gradcam-card">
                    <h3>AI Attention Heatmap</h3>

                    <img
                        src="${escapeHTML(heatmap)}"
                        alt="Grad-CAM attention heatmap"
                        loading="lazy"
                    >

                    <p>
                        Colour intensity represents the relative
                        attention of the model.
                    </p>
                </article>

                <article class="gradcam-card">
                    <h3>Leaf Attention Overlay</h3>

                    <img
                        src="${escapeHTML(overlay)}"
                        alt="Grad-CAM heatmap overlaid on the leaf image"
                        loading="lazy"
                    >

                    <p>
                        The heatmap is superimposed on the original
                        leaf photograph for visual interpretation.
                    </p>
                </article>

            </div>

            <div class="gradcam-information">
                <strong>Visualization Details</strong>

                <div>
                    <span>Method</span>
                    <b>${escapeHTML(gradcam.method || "Grad-CAM")}</b>
                </div>

                <div>
                    <span>Target layer</span>
                    <b>${escapeHTML(gradcam.target_layer || "Not available")}</b>
                </div>

                <p>
                    Important: Highlighted regions indicate areas
                    influencing the AI prediction. They do not
                    independently confirm infected tissue or disease severity.
                </p>
            </div>

        </section>
    `;
}

// --------------------------------------------------
// DISPLAY PREDICTION RESULTS
// --------------------------------------------------

function displayResults(data) {

    const predictions = Array.isArray(data.top_predictions)
        ? data.top_predictions
        : [];

    const bestPrediction = predictions[0] || {};

    const diseaseName =
        data.predicted_disease ||
        data.disease_name ||
        bestPrediction.disease_name ||
        bestPrediction.class_name ||
        "Prediction unavailable";

    const confidence =
        data.confidence ??
        bestPrediction.confidence;

    const selectedCrop =
        data.selected_crop ||
        bestPrediction.crop ||
        cropInput.value;

    const modelName = data.model_name || "MobileNetV2";

    const dimensions =
        data.original_width && data.original_height
            ? `${data.original_width} × ${data.original_height}`
            : "Not available";

    let predictionsHTML = "";

    if (predictions.length > 0) {

        predictionsHTML = predictions.map((item, index) => {

            const name =
                item.disease_name ||
                item.class_name ||
                "Unknown";

            return `
                <div class="prediction-row">
                    <span>
                        ${index + 1}. ${escapeHTML(name)}
                    </span>

                    <strong>
                        ${escapeHTML(formatConfidence(item.confidence))}
                    </strong>
                </div>
            `;
        }).join("");

    } else {
        predictionsHTML = "<p>Top predictions are not available.</p>";
    }

    const gradcamHTML = renderGradCAM(data.gradcam);
    const recoveryHTML = renderRecoveryAdvisor(data.recovery_advice);

    result.innerHTML = `

        <div class="analysis-result-card">

            <div class="result-success-heading">
                <span class="success-indicator">✓</span>

                <div>
                    <span class="result-eyebrow">ANALYSIS COMPLETE</span>
                    <h2>AI Analysis Successful!</h2>
                </div>
            </div>

            <div class="result-primary">

                <span class="result-section-label">
                    PREDICTED CONDITION
                </span>

                <h3>${escapeHTML(diseaseName)}</h3>

                <div class="confidence-display">
                    <span>Model confidence</span>
                    <strong>
                        ${escapeHTML(formatConfidence(confidence))}
                    </strong>
                </div>

            </div>

            <div class="result-details">

                <div>
                    <span>Selected Crop</span>
                    <strong>${escapeHTML(formatLabel(selectedCrop))}</strong>
                </div>

                <div>
                    <span>AI Model</span>
                    <strong>${escapeHTML(modelName)}</strong>
                </div>

                <div>
                    <span>Original Image</span>
                    <strong>${escapeHTML(dimensions)}</strong>
                </div>

            </div>

            <div class="top-predictions">
                <h3>Top 3 Predictions</h3>
                ${predictionsHTML}
            </div>

            <p class="prediction-disclaimer">
                AI predictions are decision-support information.
                Confirm the result with a qualified agricultural
                expert before taking crop treatment decisions.
            </p>

        </div>

        ${gradcamHTML}

        ${recoveryHTML}

    `;

    result.style.display = "block";
}

// --------------------------------------------------
// API ERROR MESSAGE
// --------------------------------------------------

function getAPIErrorMessage(data) {

    if (typeof data.detail === "string") {
        return data.detail;
    }

    if (data.detail && typeof data.detail === "object") {
        return data.detail.message ||
            JSON.stringify(data.detail);
    }

    return data.message || "Unknown API error";
}

// --------------------------------------------------
// ANALYSE LEAF
// --------------------------------------------------

analyzeBtn.addEventListener("click", async () => {

    if (!selectedFile) {
        alert("Please upload a leaf image first.");
        return;
    }

    const formData = new FormData();

    formData.append("file", selectedFile);
    formData.append("crop", cropInput.value);

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analysing Leaf...";

    result.style.display = "block";

    result.innerHTML = `
        <div class="analysis-loading">
            <div class="loading-spinner"></div>
            <h3>Analysing your leaf...</h3>
            <p>
                MobileNetV2 is processing your image and generating
                its visual explanation and recovery guidance.
            </p>
        </div>
    `;

    try {

        const response = await fetch("/api/upload", {
            method: "POST",
            body: formData
        });

        const responseText = await response.text();

        let data;

        try {
            data = JSON.parse(responseText);
        } catch {
            data = { detail: responseText };
        }

        if (!response.ok) {
            throw new Error(getAPIErrorMessage(data));
        }

        displayResults(data);

    } catch (error) {

        result.style.display = "block";

        result.innerHTML = `
            <div class="analysis-error">
                <h3>Analysis Failed</h3>
                <p>${escapeHTML(error.message)}</p>
                <p>
                    Please check your image and crop selection,
                    then try again.
                </p>
            </div>
        `;

    } finally {

        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "Analyse Leaf";

    }
});

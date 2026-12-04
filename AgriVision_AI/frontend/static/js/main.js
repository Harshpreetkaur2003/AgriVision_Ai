
async function loadModelStatus() {
    const systemStatus = document.getElementById("systemStatus");
    const sidebarStatus = document.getElementById("sidebarModelStatus");
    const modelState = document.getElementById("modelState");

    try {
        const response = await fetch("/api/model-status");

        if (!response.ok) {
            throw new Error("Model status unavailable");
        }

        const data = await response.json();

        const ready = Boolean(
            data.model_file_exists &&
            data.class_mapping_exists
        );

        const loaded = Boolean(data.model_loaded);

        if (systemStatus) {
            systemStatus.textContent = ready
                ? "AI service available"
                : "Model files unavailable";
        }

        if (sidebarStatus) {
            sidebarStatus.textContent = loaded
                ? "Model loaded"
                : ready
                    ? "Ready on first analysis"
                    : "Check configuration";
        }

        if (modelState) {
            modelState.textContent = loaded
                ? "Loaded"
                : ready
                    ? "Available"
                    : "Unavailable";
        }

    } catch (error) {
        if (systemStatus) {
            systemStatus.textContent = "Status unavailable";
        }

        if (sidebarStatus) {
            sidebarStatus.textContent = "Unable to connect";
        }

        if (modelState) {
            modelState.textContent = "Unavailable";
        }
    }
}

document.addEventListener("DOMContentLoaded", loadModelStatus);

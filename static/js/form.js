
document.addEventListener("DOMContentLoaded", () => {
    const modeInputs = document.querySelectorAll('input[name="mode"]');
    const scenarioSelect = document.getElementById("scenario");
    const scenarioHelp = document.getElementById("scenario-help");

    const sizeSelect = document.getElementById("message_size");
    const customSizeContainer = document.getElementById("custom-size-container");
    const customSizeInput = document.getElementById("custom_message_size");

    function updateScenarioAvailability() {
        const selectedMode = document.querySelector(
            'input[name="mode"]:checked'
        );

        const isIndividual = selectedMode?.value === "individual";

        scenarioSelect.disabled = !isIndividual;

        scenarioHelp.textContent = isIndividual
            ? "Este selector se utiliza para elegir el escenario individual."
            : "Modo comparativo activo: se ejecutarán los tres escenarios. El selector está deshabilitado.";
    }

    function updateCustomSizeAvailability() {
        const isCustom = sizeSelect.value === "custom";

        customSizeContainer.hidden = !isCustom;
        customSizeInput.disabled = !isCustom;
        customSizeInput.required = isCustom;

        if (!isCustom) {
            customSizeInput.value = "";
        }
    }

    modeInputs.forEach((input) => {
        input.addEventListener("change", updateScenarioAvailability);
    });

    sizeSelect.addEventListener("change", updateCustomSizeAvailability);

    updateScenarioAvailability();
    updateCustomSizeAvailability();
});

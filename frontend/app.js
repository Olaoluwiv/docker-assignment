
const calculatorForm = document.getElementById("calculator-form");
const resultSection = document.getElementById("result");
const resultMessage = document.getElementById("result-message");
const resetButton = document.getElementById("reset-button");

const API_URL = "/api/calculate";

// Handle calculator form submission
calculatorForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const firstName = document.getElementById("first-name").value.trim();
    const secondName = document.getElementById("second-name").value.trim();

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                first_name: firstName,
                second_name: secondName
            })
        });

        if (!response.ok) {
            throw new Error("Unable to calculate compatibility.");
        }

        const data = await response.json();

        resultMessage.textContent =
            `${data.first_name} and ${data.second_name}: ` +
            `${data.compatibility_score}% compatibility. ${data.message}`;

        resultSection.hidden = false;

    } catch (error) {
        resultMessage.textContent =
            "Something went wrong. Please check that the backend is running.";

        resultSection.hidden = false;
        console.error(error);
    }
});

// Reset calculator
resetButton.addEventListener("click", () => {
    calculatorForm.reset();
    resultSection.hidden = true;
    resultMessage.textContent = "";
});


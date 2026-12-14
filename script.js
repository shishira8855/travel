
// Emission factors
const emissionFactors = {
    car: 0.21,
    bus: 0.10,
    metro: 0.04
};

// Add travel leg
function addLeg(distance = "", mode = "car") {

    const template = document.getElementById("legTemplate");

    const clone = template.content.cloneNode(true);

    clone.querySelector(".distance").value = distance;
    clone.querySelector(".mode").value = mode;

    document.getElementById("legs").appendChild(clone);
}

// Remove travel leg
function removeLeg(button) {
    button.parentElement.remove();
}

// Calculate emissions
function calculateEmissions() {

    const target = Number(document.getElementById("target").value);

    if (
        document.getElementById("target").value.trim() === "" ||
        !Number.isFinite(target) ||
        target < 0
    ) {
        alert("Enter a valid emissions target.");
        return;
    }

    const distances = document.querySelectorAll(".distance");
    const modes = document.querySelectorAll(".mode");

    if (distances.length === 0) {
        alert("Add at least one travel leg.");
        return;
    }

    let totalEmissions = 0;
    let travelData = [];

    // Calculate each travel leg
    for (let i = 0; i < distances.length; i++) {

        const distanceText = distances[i].value;
        const distance = Number(distanceText);
        const mode = modes[i].value;

        if (
            distanceText.trim() === "" ||
            !Number.isFinite(distance) ||
            distance <= 0
        ) {
            alert("Enter a valid distance for every travel leg.");
            distances[i].focus();
            return;
        }

        const emissions = distance * emissionFactors[mode];

        totalEmissions += emissions;

        travelData.push({
            distance: distance,
            mode: mode,
            emissions: emissions
        });
    }

    // Display results
    document.getElementById("results").hidden = false;

    document.getElementById("total").innerText =
        totalEmissions.toFixed(2) + " kg";

    document.getElementById("targetResult").innerText =
        target.toFixed(2) + " kg";

    // Check target
    const status = document.getElementById("status");

    if (totalEmissions <= target) {

        status.className = "good";
        status.innerText = "Great! Your trip is within the target.";

    } else {

        status.className = "over";
        status.innerText = "Your trip exceeds the target.";
    }

    // Display travel breakdown
    const breakdown = document.getElementById("breakdown");

    breakdown.innerHTML = "";

    travelData.forEach((leg, index) => {

        const p = document.createElement("p");

        p.textContent =
            `Leg ${index + 1}: ${leg.distance} km by ${leg.mode} = ${leg.emissions.toFixed(2)} kg CO₂e`;

        breakdown.appendChild(p);
    });

    // Suggest changing car to bus
    suggestChange(travelData, totalEmissions, target);
}

// Suggest a change
function suggestChange(travelData, total, target) {

    const suggestion = document.getElementById("suggestion");

    suggestion.hidden = true;

    if (total <= target) {
        return;
    }

    let bestOption = null;

    travelData.forEach((leg, index) => {

        if (leg.mode === "car") {

            const busEmissions =
                leg.distance * emissionFactors.bus;

            const revisedTotal =
                total - leg.emissions + busEmissions;

            if (
                bestOption === null ||
                revisedTotal < bestOption.revised
            ) {
                bestOption = {
                    index: index,
                    distance: leg.distance,
                    revised: revisedTotal,
                    saving: leg.emissions - busEmissions
                };
            }
        }
    });

    if (bestOption === null) {

        document.getElementById("suggestionText").innerText =
            "No car journey is available to replace with a bus.";

        document.getElementById("revised").innerText =
            "Review your other travel options.";

    } else {

        document.getElementById("suggestionText").innerText =
            `Replace car ride ${bestOption.index + 1} (${bestOption.distance} km) with a bus. This could save ${bestOption.saving.toFixed(2)} kg CO₂e.`;

        document.getElementById("revised").innerText =
            `Revised emissions: ${bestOption.revised.toFixed(2)} kg. ` +
            (bestOption.revised <= target
                ? "Your trip is now within the target!"
                : "Your trip still exceeds the target.");
    }

    suggestion.hidden = false;
}

// Sample challenge data
addLeg(6, "car");
addLeg(8, "metro");

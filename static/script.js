function generateEvent() {
    const event = document.getElementById("event").value;
    const budget = document.getElementById("budget").value;
    if(event === "" || budget === ""){
        alert("⚠ Please enter event type and budget.");
        return;
    }
    fetch("/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            event: event,
            budget: budget
        })
    })
    .then(response => response.json())
    .then(data => {
        alert("✅ Your event is successfully planned!");
        document.getElementById("output").innerText =
        data.response;
    })
    .catch(error => {
        console.error("Error:", error);
        alert("❌ Failed to generate event.");
    });
    result.innerHTML = generatedText + `
`;
}
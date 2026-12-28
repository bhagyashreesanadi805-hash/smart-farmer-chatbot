async function sendMessage() {

    const input = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");

    const message = input.value.trim();

    if (message === "") {
        alert("Please enter your farming question!");
        return;
    }

    // Display farmer's message
    const userDiv = document.createElement("div");
    userDiv.className = "message user";
    userDiv.textContent = message;
    chatBox.appendChild(userDiv);

    input.value = "";

    // Display loading message
    const botDiv = document.createElement("div");
    botDiv.className = "message bot";
    botDiv.textContent = "Thinking... 🌱";
    chatBox.appendChild(botDiv);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.reply || "Server error");
        }

        botDiv.textContent = data.reply;

    } catch (error) {

        botDiv.textContent =
            "Sorry! Unable to connect. Please try again.";

        console.error(error);
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}

// Send message using Enter key
document.getElementById("user-input")
    .addEventListener("keydown", function(event) {

        if (event.key === "Enter") {
            sendMessage();
        }

    });
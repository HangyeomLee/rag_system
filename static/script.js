document.addEventListener("DOMContentLoaded", () => {
    const userInput = document.getElementById("userInput");
    const sendButton = document.getElementById("sendButton");
    const chatBox = document.getElementById("chatBox");

    // Send message on button click
    sendButton.addEventListener("click", sendMessage);

    // Send message on Enter key press
    userInput.addEventListener("keypress", (event) => {
        if (event.key === "Enter") {
            sendMessage();
        }
    });

    function sendMessage() {
        const question = userInput.value.trim();
        if (!question) return;

        appendMessage("user", question);
        userInput.value = "";
        showThinking(true);

        // API call
        fetch("/api/question", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ question }),
        })
        .then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            appendMessage("bot", data.message);
        })
        .catch(error => {
            console.error("Error:", error);
            appendMessage("bot", "I apologize, an error occurred while generating the response.");
        })
        .finally(() => {
            showThinking(false);
        });
    }

    function appendMessage(sender, text) {
        const messageDiv = document.createElement("div");
        messageDiv.classList.add("message", sender === "user" ? "user-message" : "bot-message");
        
        // Convert markdown-style list to HTML
        text = text.replace(/
/g, "<br>");
        text = text.replace(/-\s/g, "<li>");

        messageDiv.innerHTML = `<p>${text}</p>`;
        chatBox.appendChild(messageDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function showThinking(isThinking) {
        let thinkingMessage = document.querySelector(".thinking");
        if (isThinking) {
            if (!thinkingMessage) {
                thinkingMessage = document.createElement("div");
                thinkingMessage.classList.add("message", "bot-message", "thinking");
                thinkingMessage.innerHTML = "<p>Thinking for a moment...</p>";
                chatBox.appendChild(thinkingMessage);
                chatBox.scrollTop = chatBox.scrollHeight;
            }
        } else {
            if (thinkingMessage) {
                chatBox.removeChild(thinkingMessage);
            }
        }
    }
});

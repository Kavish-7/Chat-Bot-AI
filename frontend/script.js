
const chatToggle = document.getElementById("chat-toggle");
const chatWidget = document.getElementById("chat-widget");
const chatClose = document.getElementById("chat-close");

const chatForm = document.getElementById("chat-form");
const chatInput = document.getElementById("chat-input");
const chatMessages = document.getElementById("chat-messages");

const sendButton = chatForm.querySelector('button[type="submit"]');

let conversationId = null;
let isSending = false;

// Always open the chat explicitly
function openChat() {
    chatWidget.classList.remove("hidden");
    chatInput.focus();
}

// Close chat only when close button is clicked
function closeChat() {
    chatWidget.classList.add("hidden");
}

// Open/close floating chat button
chatToggle.addEventListener("click", () => {
    if (chatWidget.classList.contains("hidden")) {
        openChat();
    } else {
        closeChat();
    }
});

// Close button
chatClose.addEventListener("click", closeChat);


// Display messages
function addMessage(message, sender) {
    const messageElement = document.createElement("div");

    messageElement.classList.add(
        sender === "user" ? "user-message" : "bot-message"
    );

    messageElement.textContent = message;

    chatMessages.appendChild(messageElement);

    chatMessages.scrollTop = chatMessages.scrollHeight;

    return messageElement;
}


// Send message to FastAPI
chatForm.addEventListener("submit", async (event) => {

    // Prevent browser form submission and page reload
    event.preventDefault();

    // Prevent duplicate requests
    if (isSending) return;

    const message = chatInput.value.trim();

    if (!message) return;

    // Make sure chat remains open
    openChat();

    isSending = true;
    sendButton.disabled = true;

    // Display user message
    addMessage(message, "user");

    chatInput.value = "";

    // Display loading message
    const loadingMessage = addMessage(
        "Thinking...",
        "bot"
    );

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/chat",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    message: message,
                    conversation_id: conversationId
                })
            }
        );

        if (!response.ok) {
            const errorText = await response.text();

            throw new Error(
                `HTTP ${response.status}: ${errorText}`
            );
        }

        const data = await response.json();

        // Save conversation ID
        if (data.conversation_id) {
            conversationId = data.conversation_id;
        }

        // Display AI response
        loadingMessage.textContent =
            data.response || "The AI returned an empty response.";

    } catch (error) {

        console.error("Chat error:", error);

        loadingMessage.textContent =
            "Unable to get a response. Please try again.";

    } finally {

        isSending = false;
        sendButton.disabled = false;

        // Keep popup visible after response
        chatWidget.classList.remove("hidden");

        chatInput.focus();

        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
});

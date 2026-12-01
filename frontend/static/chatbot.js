document.addEventListener("DOMContentLoaded", function () {
  const widget = document.querySelector("[data-chatbot]");
  if (!widget) return;

  const panel = widget.querySelector("[data-chatbot-panel]");
  const openButton = widget.querySelector("[data-chatbot-open]");
  const closeButton = widget.querySelector("[data-chatbot-close]");
  const form = widget.querySelector("[data-chatbot-form]");
  const input = widget.querySelector("#chatbot-input");
  const messages = widget.querySelector("[data-chatbot-messages]");
  const suggestions = widget.querySelector("[data-chatbot-suggestions]");
  let pending = false;

  function setOpen(open) {
    panel.hidden = !open;
    openButton.setAttribute("aria-expanded", open ? "true" : "false");
    if (open) input.focus();
  }

  function addMessage(text, sender) {
    const message = document.createElement("div");
    message.className = "chatbot-message chatbot-message-" + sender;
    message.textContent = text;
    messages.appendChild(message);
    return message;
  }

  function addResponse(data) {
    const reply = addMessage(data.reply, "assistant");
    if (Array.isArray(data.links) && data.links.length) {
      const linkList = document.createElement("div");
      linkList.className = "chatbot-links";
      data.links.forEach(function (item) {
        const link = document.createElement("a");
        link.href = item.url;
        link.textContent = item.label;
        if (/^https:\/\//i.test(item.url)) {
          link.target = "_blank";
          link.rel = "noopener noreferrer";
        }
        linkList.appendChild(link);
      });
      reply.appendChild(linkList);
    }

    suggestions.replaceChildren();
    if (Array.isArray(data.suggestions)) {
      data.suggestions.forEach(function (suggestion) {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = suggestion;
        suggestions.appendChild(button);
      });
    }
    messages.scrollTop = messages.scrollHeight;
  }

  async function sendMessage(message) {
    if (pending || !message.trim()) return;
    pending = true;
    addMessage(message, "user");
    suggestions.replaceChildren();
    const loading = addMessage("One moment...", "assistant");
    form.querySelector("button[type='submit']").disabled = true;
    try {
      const response = await fetch("/api/chatbot", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message.trim() }),
      });
      const data = await response.json();
      loading.remove();
      if (!response.ok) {
        addMessage(data.error || "Sorry, I couldn't process that. Please try again.", "assistant");
        return;
      }
      addResponse(data);
    } catch (error) {
      loading.remove();
      addMessage("I couldn't connect just now. Please try again or email Texleathindustries@gmail.com.", "assistant");
    } finally {
      pending = false;
      form.querySelector("button[type='submit']").disabled = false;
      messages.scrollTop = messages.scrollHeight;
    }
  }

  openButton.addEventListener("click", function () {
    setOpen(panel.hidden);
  });
  closeButton.addEventListener("click", function () {
    setOpen(false);
    openButton.focus();
  });
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    const message = input.value;
    input.value = "";
    sendMessage(message);
  });
  suggestions.addEventListener("click", function (event) {
    const button = event.target.closest("button");
    if (button) sendMessage(button.textContent);
  });
});

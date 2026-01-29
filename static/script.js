
function formatEvent(e) {
  const d = new Date(e.timestamp).toUTCString();

  if (e.type === "push") {
    return `${e.author} pushed to ${e.to_branch} on ${d}`;
  }

  if (e.type === "pull_request") {
    return `${e.author} submitted a pull request from ${e.from_branch} to ${e.to_branch} on ${d}`;
  }

  if (e.type === "merge") {
    return `${e.author} merged branch ${e.from_branch} to ${e.to_branch} on ${d}`;
  }
}

function loadEvents() {
  fetch("/events")
    .then(res => res.json())
    .then(data => {
      const container = document.getElementById("events");
      container.innerHTML = "";

      data.forEach(event => {
        // Card
        const card = document.createElement("div");
        card.className = "event-card";

        const type = document.createElement("div");
        type.className = "event-type";
        type.innerText = event.type.replace("_", " ").toUpperCase();

        // Event Text
        const text = document.createElement("div");
        text.className = "event-text";
        text.innerText = formatEvent(event);

        card.appendChild(type);
        card.appendChild(text);
        container.appendChild(card);
      });
    });
}

loadEvents();
setInterval(loadEvents, 15000);

document.getElementById("sendBtn").addEventListener("click", async () => {
  const name = document.getElementById("nameInput").value;
  const responseBox = document.getElementById("response");

  responseBox.textContent = "Contacting server...";

  const res = await fetch("/api/greet", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name })
  });

  const data = await res.json();
  responseBox.textContent = data.message;
});
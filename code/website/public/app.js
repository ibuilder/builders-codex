// app.js - runs in the browser. It asks the server for the RFIs and draws them
async function show() {
  const rfis = await (await fetch("/api/rfis")).json();
  const list = document.querySelector("#list");
  list.replaceChildren(...rfis.map(rfi => {
    const row = document.createElement("li");
    row.textContent = `RFI-${rfi.no}: ${rfi.subject} (${rfi.days} days)`;
    row.className = rfi.days > 10 ? "late" : "";
    return row;
  }));
}
document.querySelector("#new").addEventListener("submit", async event => {
  event.preventDefault();
  const box = document.querySelector("#subject");
  await fetch("/api/rfis", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ subject: box.value }) });
  box.value = "";
  show();
});
show();

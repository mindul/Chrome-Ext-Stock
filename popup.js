const form = document.getElementById("form");
const input = document.getElementById("query");
let sameTab = false;

input.addEventListener("keydown", (e) => {
  sameTab = e.key === "Enter" && e.shiftKey;
});

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const url = buildSearchUrl(input.value);
  if (sameTab) {
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    await chrome.tabs.update(tab.id, { url });
  } else {
    await chrome.tabs.create({ url });
  }
  window.close();
});

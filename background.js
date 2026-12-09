importScripts("search.js");

// 주소창에서 "ns" + 스페이스 + 종목명 입력 후 Enter
chrome.omnibox.setDefaultSuggestion({ description: "네이버 증권에서 '%s' 검색" });

chrome.omnibox.onInputEntered.addListener((text, disposition) => {
  const url = buildSearchUrl(text);
  if (disposition === "currentTab") {
    chrome.tabs.update({ url });
  } else {
    chrome.tabs.create({ url, active: disposition === "newForegroundTab" });
  }
});

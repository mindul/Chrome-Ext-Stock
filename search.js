// 네이버 증권 검색 URL 생성 (popup.js / background.js 공용)
const NAVER_STOCK_SEARCH = "https://m.stock.naver.com/search";

function buildSearchUrl(query) {
  const q = (query || "").trim();
  return q ? `${NAVER_STOCK_SEARCH}?q=${encodeURIComponent(q)}` : NAVER_STOCK_SEARCH;
}

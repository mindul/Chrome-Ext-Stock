# 네이버 증권 종목 검색 (Chrome 확장 프로그램)

종목명(국내/미국)이나 티커를 입력하면 [네이버 증권](https://m.stock.naver.com) 검색 페이지로 바로 이동하는 Chrome 확장 프로그램입니다.

<p align="center">
  <img src="docs/popup.png" alt="팝업 검색창 스크린샷" width="308" />
</p>

## 기능

- **팝업 검색**: 툴바의 확장 프로그램 아이콘을 눌러 종목명 입력 후 Enter
  - `Enter`: 새 탭에서 열기
  - `Shift+Enter`: 현재 탭에서 열기
- **주소창 검색**: 주소창에 `ns` 입력 → 스페이스 → 종목명 입력 후 Enter
  - 예: `ns 삼성전자`, `ns 애플`, `ns TSLA`

## 설치 방법

1. 이 저장소를 내려받습니다.
   ```bash
   git clone https://github.com/mindul/Chrome-Ext-Stock.git
   ```
2. Chrome에서 `chrome://extensions` 를 엽니다.
3. 오른쪽 위 **개발자 모드**를 켭니다.
4. **압축해제된 확장 프로그램을 로드합니다**를 눌러 내려받은 폴더를 선택합니다.

## 파일 구성

| 파일 | 설명 |
| --- | --- |
| `manifest.json` | 확장 프로그램 설정 (Manifest V3) |
| `popup.html`, `popup.js` | 툴바 팝업 검색창 |
| `background.js` | 주소창(`ns`) 검색 처리 서비스 워커 |
| `search.js` | 네이버 증권 검색 URL 생성 (팝업·백그라운드 공용) |
| `icons/` | 16/32/48/128px 아이콘 |
| `tools/make_icons.py` | 아이콘 생성 스크립트 (외부 의존성 없음) |

## 아이콘 다시 만들기

```bash
python3 tools/make_icons.py          # icons/ 폴더에 생성
python3 tools/make_icons.py 출력폴더  # 다른 폴더에 생성
```

## 권한

별도의 권한을 요청하지 않습니다. 입력한 검색어는 네이버 증권 검색 URL(`https://m.stock.naver.com/search?q=...`)로만 전달됩니다.

# 천기(天機) 사주 — oouuu2-dot.github.io

생년월일시로 보는 정통 사주 웹앱입니다. GitHub Pages 루트 도메인 **https://oouuu2-dot.github.io/** 에서 서비스됩니다.

- 단일 HTML 파일(`index.html`) — 외부 CDN·폰트·이미지 의존 없음
- 모든 계산(음양력 변환·절기·사주팔자·십신·궁합)은 브라우저 안에서만 이루어지고, 입력값은 서버로 전송되지 않습니다.
- 포함 기능: 오늘의 운세 · 정통 사주·오행 · 2026/2027 신년운세 · 궁합 · 오늘의 카드

## 배포 파일

| 파일 | 설명 |
| --- | --- |
| `index.html` | 사이트 본문 (빌드 산출물) |
| `robots.txt` | 검색 로봇 허용 + 사이트맵 위치 |
| `sitemap.xml` | 사이트맵 |
| `.nojekyll` | GitHub Pages Jekyll 처리 비활성화 |

## 수정 방법

소스는 별도 작업 공간의 `work/saju-app/`에 있습니다. `src/head.html`·`src/app.js` 등을 고친 뒤
`python3 _build/build.py`로 `index.html`을 다시 만들고, 이 저장소의 `index.html`을 교체해 커밋합니다.

## 주소

- 현재: https://oouuu2-dot.github.io/
- 이전 임시 주소: https://oouuu2-dot.github.io/ai-team-room/saju/

## 고지

본 사이트는 오락과 자기 성찰을 위한 참고용 콘텐츠이며, 의료·투자·법률 등 중요한 결정의 근거로 사용할 수 없습니다.
자세한 내용은 사이트 하단의 개인정보처리방침·면책조항을 참고하세요.

# 로또 6/45 번호 추천기

1회부터 최신 회차까지 전체 당첨번호를 분석해, 13마리 동물 친구들이 각자의 기준으로 번호를 뽑아 주는 웹페이지입니다.

- 정적 사이트: `index.html` + `data.json` + `chars/`(캐릭터 그림) + `sfx/`(효과음)
- 매주 일·월 오전 10:47(KST)에 GitHub Actions가 최신 당첨번호를 받아 `data.json`을 갱신합니다 (`.github/workflows/update-data.yml`). Actions 탭에서 수동 실행도 됩니다.
- 데이터 출처: 동행복권 공개 당첨번호 (커뮤니티 집계 [smok95/lotto](https://github.com/smok95/lotto) 경유)

로또는 매 회 독립 추첨이라 과거 통계가 당첨 확률을 바꾸지 않습니다. 재미로만 사용하세요.

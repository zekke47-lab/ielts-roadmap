# IELTS GT Roadmap

ChatGPT와 Claude가 공동 관리하는 로드맵입니다. `main/index.html`이 유일한 웹 원본입니다.

화면은 탭 3개입니다: **오늘 루틴**(날짜별 체크리스트) · **IELTS 로드맵**(진단·과목별 학습법·주차 계획·주제 은행) · **캐나다 로드맵**(WES·CAMRT·취업·워홀·영주권 단계).

## 수정 규칙

- 수정 전 main의 최신 index.html과 README.md를 읽고 기존 변경을 보존합니다.
- 기존 Notion 학습 지침, 복습 간격, 단계 및 승인 규칙을 임의 변경하지 않습니다.
- 오늘 루틴의 복습 항목(시트 복습: 리스닝·스피킹·단어 / 노션 복습: 문법+·회화 문답·IELTS 스피킹)은 사용자가 직접 요청하지 않는 한 지우거나 바꾸지 않습니다.
- 개인 점수, 답안 원문, 비공개 Notion 링크, 개인정보(이름·연락처·이메일·학교·병원 이름 등)를 이 공개 저장소에 커밋하지 않습니다. 개인 기록은 Notion 또는 브라우저 로컬 저장소에만 보관합니다.
- 날짜별 체크리스트, 학습시간 선택, 점수 입력, 메모, JSON 내보내기/가져오기 기능 및 모바일 호환성을 유지합니다.
- 수정 후 HTML/JS 검증 및 변경 요약을 제공합니다. 다른 저장소는 건드리지 않습니다.

## 어디를 고치면 되나

`index.html` 아래쪽 `<script>` 맨 앞에 데이터가 모여 있습니다.

| 바꾸고 싶은 것 | 고칠 곳 |
|---|---|
| 오늘 루틴 항목 | `ROUTINE` (days: 0=일 … 6=토, plan: 평일 6/7/8시간 선택, cond: '오늘 해당 없음' 버튼) |
| 주차별·요일별 실제 학습 내용 | `TRAINING`, `adaptiveTask` (기존 시간과 ID는 유지) |
| 복습 묶음 시간 | `GROUP_MIN` |
| 주차별 목표 | `WEEKS` (시작일 `START`) |
| 주제 은행 | `BANK` |
| 캐나다 로드맵 | `PHASES`, `DD`, `INQ`, `NOTES`, `VALS` |

항목 `id`는 바꾸지 않습니다. 체크 기록이 id에 묶여 있습니다.

## 배포

GitHub Settings → Pages → Deploy from a branch → main / (root) → Save. 주소: https://zekke47-lab.github.io/ielts-roadmap/

개인 기록은 자동 동기화되지 않습니다. 다른 기기로 옮길 때는 JSON 내보내기/가져오기를 사용합니다. (이전 버전 `ielts-roadmap-v1` 기록은 처음 열 때 점수·메모가 자동으로 옮겨집니다.)

2026-12-08: 시트 복습 항목과 45분은 그대로 유지. Notion 기존 45분에 R/L/W 도래 복습 항목 추가. 주차별 과제는 TRAINING/adaptiveTask로 자동 변경하며, 기존 기록 ID와 저장 키를 유지한다. Notion 복습 일정은 웹에서 자동 조회하지 않는다.

2026-12-16: 오늘 루틴에 '오늘의 청크 1개'(iv-chunk, 20분) 추가. 단어장 플래시카드 링크를 Tide로 변경(id·시간 유지). Tide 질문 카드에 2단계 힌트(H)·'청크 넣어 다시 대답하기'(A)·힌트 기록(srs2의 hints)을 추가.

## 시험 연습장 (practice/)

`practice/` 폴더는 IELTS on computer와 비슷한 화면의 리딩·리스닝·라이팅 연습장과 공용 단어장입니다. 주소: https://zekke47-lab.github.io/ielts-roadmap/practice/ — 문제 만드는 규칙과 파일 형식은 `practice/README.md`를 따릅니다. 로드맵(`index.html`)과는 따로 동작합니다.

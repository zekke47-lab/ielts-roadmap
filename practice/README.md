# IELTS 컴퓨터 시험 연습장 (Claude·ChatGPT 공용)

주소: https://zekke47-lab.github.io/ielts-roadmap/practice/ · 단어장: https://zekke47-lab.github.io/ielts-roadmap/practice/vocab.html

실제 IELTS on computer와 비슷한 화면에서 리딩·리스닝·라이팅 연습 문제를 푸는 곳입니다. 문제와 단어장은 이 폴더의 JSON 파일이 원본이며, Claude와 ChatGPT 모두 이 파일을 읽고 추가합니다.

## 공개 저장소 규칙

- 개인 점수, 답안 원문, 비공개 Notion 링크, 개인정보는 커밋하지 않습니다. 응시 기록과 형광펜·메모는 사용자의 브라우저에만 저장됩니다.
- 이 폴더의 문제는 모두 AI가 만든 연습 문제입니다. `source`에 만든 AI와 날짜를 적고, 공식 문제라고 쓰지 않습니다. 점수를 공식 밴드로 바꾸지 않습니다.
- 공식 문제(Cambridge, British Council 등)를 옮겨 적지 않습니다.

## 화면 기능 (실제 시험과 맞춘 것)

- 위쪽: 남은 시간(숨기기 가능), 메모장, 설정(글자 크기 3단계, 색 4가지), 도움말. 리스닝은 음량 조절.
- 가운데: 왼쪽 지문 / 오른쪽 문제, 가운데 막대를 끌어 너비 조절.
- 글자를 고른 뒤 오른쪽 클릭 → 형광펜 / 메모. 형광펜 위에서 오른쪽 클릭 → 지우기. 메모는 오른쪽 메모장에 쌓임.
- 아래쪽: 파트별 문제 번호 막대(답한 문제는 밑줄, '다시 볼 문제'는 주황 모서리), 이전·다음, 제출.
- 시간 10분·5분 남으면 알림, 0분이면 자동 제출. 연습용으로 일시정지와 '← 목록'(브라우저 뒤로가기도 됨)이 있고, 나가면 시간이 멈춤. 일시정지 횟수는 결과에 기록됨. 답과 형광펜은 자동 저장되어 창을 닫아도 이어서 풀 수 있음.
- 리스닝: 음원 한 번만 재생, 멈춤·되감기 없음, 끝난 뒤 답 확인 시간(기본 2분).
- 라이팅: Task 1·2 전환, 단어 수 자동 표시, 복사·붙여넣기 가능.
- 제출 후: 문제별 내 답·정답·근거 문단 표, '결과 복사' 버튼(AI에게 붙여 넣는 기록, 라이팅은 답안 전체).

## 문제 만드는 원칙

1. 사용자의 최근 약점(Notion 'IELTS 복습'·역량 현황판)을 먼저 노린다. 약점이 없거나 억지로 맞춰야 하면, 실제 시험 수준의 새 문제를 만든다.
2. 모르는 단어를 일부러 정답 자리에 넣지 않는다. 단어 뜻은 `vocab.json` 단어장으로 따로 복습한다. 리딩에서 어휘는 '문제는 쉬운 말, 지문은 그 단어'처럼 바꿔 말하기 자리에 자연스럽게 둔다.
3. 문제 문장이 지문을 그대로 베끼지 않게 한다. 실제 시험처럼 바꿔 말하고, 비슷한 숫자·단위·보기를 섞는다.
4. 실제 시험 형식을 따른다: 리딩 GT 섹션 길이와 문제 유형(TRUE/FALSE/NOT GIVEN, 빈칸, 문단 찾기, 객관식 등), 지시문 단어 수 제한, 섹션당 시간.
5. 문제마다 `evidence`(근거 문단)와 `skill`(노리는 약점)을 적는다.
6. 복습은 전체 시험을 다시 쓰지 않는다. Notion 복습 항목의 '핵심 행동'과 검증 기준에 맞춘 짧은 과제로 만든다 (예: 라이팅 문장 5개, 편지 핵심 문장, 본론 한 문단).

## 파일 구조

```
practice/
  index.html        시험 화면
  vocab.html        단어장 플래시카드
  vocab.json        공용 단어장
  tests/index.json  시험 목록 (새 시험을 만들면 여기에 한 줄 추가)
  tests/r-001.json  시험 파일 (r=리딩, l=리스닝, w=라이팅 전체 시험, wr=라이팅 복습(짧은 답), 번호는 이어서)
  audio/            리스닝 음원 (mp3)
```

## 시험 파일 형식

```json
{
  "id": "r-002", "skill": "reading", "module": "GT",
  "title": "보이는 제목", "source": "AI-made practice (만든 AI, 날짜). Not official.",
  "timeLimitMin": 20,
  "parts": [
    {
      "title": "Section 1",
      "passage": "<h2>제목</h2><h3>A</h3><p>지문 HTML</p>",
      "groups": [
        { "title": "Questions 1–6", "instructions": "지시문 HTML", "type": "tfng",
          "items": [ { "n": 1, "text": "문장", "answer": "TRUE", "evidence": "A", "skill": "노리는 약점" } ] },
        { "title": "Questions 7–10", "instructions": "...", "type": "gap", "maxWords": 2,
          "items": [ { "n": 7, "text": "빈칸은 ___ 로 표시", "answer": ["three shifts", "3 shifts"], "evidence": "B" } ] },
        { "title": "Questions 11–13", "instructions": "...", "type": "choice", "options": ["보기1", "보기2", "보기3", "보기4"],
          "items": [ { "n": 11, "text": "질문", "answer": "B" } ] },
        { "title": "Questions 14–16", "instructions": "...", "type": "match", "options": [ { "key": "A" }, { "key": "B" } ],
          "items": [ { "n": 14, "text": "정보", "answer": "A" } ] }
      ]
    }
  ]
}
```

- `type`: `gap`(빈칸, `maxWords`로 단어 수 제한 표시), `tfng`, `ynng`, `choice`(보기 A·B·C… 자동 부여, 문제마다 `options`를 따로 줄 수도 있음), `match`(드롭다운).
- `answer`는 정답이 여러 형태면 배열로 모두 적는다 (예: `"3 shifts"`, `"three shifts"`). 대소문자·끝 마침표는 무시하고 채점한다.
- 리스닝: 최상위에 `"audio": "audio/l-001.mp3"`, `"checkMin": 2`, `"transcript": "대본 HTML"`(제출 후에만 보임). 파트에는 `passage` 없이 `groups`만 둔다. 음원 안에 파트별 문제 읽을 시간을 넣는다.
- 라이팅: 파트마다 `prompt`(문제 HTML)를 두고, 전체 시험에서는 `minWords`도 지정합니다. `groups`는 사용하지 않습니다.
- 라이팅 복습: `review`에 `label`(복습 이름)과 선택 사항인 `next`(제출 후 안내)를 넣습니다. 각 파트의 `reviewChecks`는 문자열 배열이며, 제출 후 화면과 복사 기록에 표시합니다. 파트에 `planningLabel`을 지정하면 문제 해석 메모를 답안과 따로 입력하고 복사할 수 있습니다. 문제에는 응답 형식과 과제 요구를 쓰고, 답안 예시·풀이 순서·복습 기준은 처음 쓰는 동안 표시하지 않습니다.

## 단어장 형식 (`vocab.json`)

`{ "id": "v008", "word": "단어나 표현", "ko": "한국어 뜻", "example": "IELTS에 나올 만한 예문", "pair": "헷갈리는 짝·메모", "added": "YYYY-MM-DD" }` — `id`는 이어서 붙이고, 이미 있는 단어는 다시 넣지 않는다.

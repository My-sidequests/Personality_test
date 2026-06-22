# Typage

A static personality type test identifying 1 of 32 types across a custom system combining MBTI, Linda Berens' Interaction Styles, and cognitive function pairs.

No dependencies beyond the Python standard library.

---

##Prerequisites

Having python3 installed.

## Quick start

Download the zip file, open it, the right click in your download folder and choose "open with the console".
When the black box is opened, cut and paste the command below in it. It will happen the test in your browser.

```bash
python3 Personality_test-main/start.py
```

That's it. The server starts and the test opens in your browser automatically.

Press `Ctrl+C` to stop.

---

## How the test works

### Part 1 — Interaction Style (questions 1–10)

Each question presents 4 statements mapped to Linda Berens' four Interaction Style groups:

| Group | MBTI types |
|---|---|
| In-Charge | ESTJ, ENTJ, ESTP, ENFJ |
| Chart-the-Course | ISTJ, INTJ, ISTP, INFJ |
| Get-Things-Going | ESFJ, ENTP, ESFP, ENFP |
| Behind-the-Scenes | ISFJ, INTP, ISFP, INFP |

The user drag-ranks 4 statements from most to least representative. Weights: 1st = 4 pts, 2nd = 3 pts, 3rd = 2 pts, 4th = 1 pt. The group with the highest cumulative score after 10 questions wins, and its 4 MBTI types become the candidates for Part 2.

### Part 2 — Cognitive Function Pair (questions 11–20)

10 more drag-rank questions targeting the 8 cognitive functions:

- **Perception bloc (Q11–15):** Se · Si · Ne · Ni
- **Judgment bloc (Q16–20):** Te · Ti · Fe · Fi

Each candidate MBTI type has 2 valid subtypes (e.g. INTJ → Ni-Te or Ni-Fi). The subtype whose two functions scored highest combined is the result.

### Result

- MBTI type code + dominant/auxiliary function pair
- Type name (e.g. *L'architecte*)
- Social sphere: Work · Friendship · Romance
- Growth axis

> Social descriptions are currently placeholders, ready to be filled in per type.

---

## Customising type descriptions

In `index.html`, find `getGenericDesc()` and replace the placeholder strings:

```js
function getGenericDesc(typeCode, subtype) {
  // typeCode: e.g. 'INTJ'
  // subtype.funcs: e.g. ['Ni', 'Te']
  return {
    work_fr: '...', work_en: '...',
    friend_fr: '...', friend_en: '...',
    romance_fr: '...', romance_en: '...',
    growth_fr: '...', growth_en: '...',
  };
}
```

---

## Features

- FR / EN toggle (live, mid-test)
- Light / Dark theme toggle
- Progress bar across 20 questions
- Drag-to-rank on desktop and mobile (touch support)
- Back navigation with answer preservation
- Statement order shuffled per run via seeded PRNG
- Fully stateless — no cookies, no storage, no backend logic

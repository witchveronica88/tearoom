# Tearoom (나의 찻장)

## 이 채팅창

- 채팅 이름: 🫖 tearoom
- 맡는 것: 북마크(https://bookmark.witchveronica88.workers.dev)의 '기록 › 나의 찻장' 링크, https://witchveronica88.github.io/tearoom/, 저장소 witchveronica88/tearoom
- 이 저장소 일은 이 채팅에서 한다.

## 공통 뼈대 (북마크의 모든 사이트가 함께 맞추는 뼈대)

The owner decided on 2026-12-12 (font sizes changed on 2026-12-13) that every site in the bookmark shares one skeleton. The source is `DESIGN.md` in witchveronica88/bookmark; when it changes, update this section and the site. Colors, title fonts, icons and decoration stay free.

- Font sizes, only these six tokens (no raw px in `font-size`): `--fs-xl` 20px (screen title, big numbers; the screen title is bold so it stands apart from 18px) · `--fs-l` 18px (subheadings) · `--fs-m` 16px (body, inputs) · `--fs-s` 14px (secondary text, tables, tabs) · `--fs-xs` 12px (tiny marks and badges only, never reading text) · `--fs-xxs` 10px (tiny footnotes such as sources or units, only where really needed; never for text that must be read or for buttons). This site uses 10 only for the photo credit line, and does not use 12.
- Weights 400 and 700 only.
- One font for everything, titles too: Pretendard, loaded from jsDelivr (`pretendard@1.3.9` variable, the same as tea-note) without holding up the page. The owner asked for a single font on 2026-12-31; don't add a title font again. Chinese characters aren't in Pretendard and show in the device's own font.
- Text colors have three roles: body (dark), secondary (gray), accent (where you are). Gray text must reach 4.5:1 in light and dark.
- Phone side margin 16px. Spacing values from 4 · 8 · 12 · 16 · 24 · 32.
- Buttons, tabs and chips have a tap area of at least 44×44px (the visible shape may be smaller; widen it with padding). Inline links inside text are the only exception.
- Corners: small buttons and chips 8px (`--radius`) · cards and gray panels 12px (`--card-radius`) · big panels 16px · pills half their height · round buttons 50%.
- Dark mode follows the phone setting; only colors change.
- Phone: no sideways scroll at 360px; `word-break: keep-all`; nothing overflows with large text (check with every `--fs-*` × 1.3); never block pinch zoom (no `maximum-scale` / `user-scalable`); hover color changes only inside `@media (hover: hover)`.
- This site's exception: none.

A personal tea log served by GitHub Pages at https://witchveronica88.github.io/tearoom/.
Every tea the owner sends (photos, messages) goes into 기록, with full details; the teas the owner keeps are marked 소장 (★) and also show in 찻장. It is public (the owner was offered a login lock on 2026-12-30 and chose to leave it public: don't ask again), and separate from the owner's private shared notes (witchveronica88/tea-note): never copy class-note content from there.
What goes here is universal tea knowledge, Western tea first (the owner, 2026-12-31: "티룸에 있는 정보는 가능하면 '보편적인' 걸 가지고 오고 싶어 … 가능하면 서양에 중점"). Specialist pu-erh history stays in tea-note.
The UI is in Korean. Write user-facing text in Korean, in plain, natural sentences.
The structure follows the owner's wine log (witchveronica88/wine); when a rule here is silent, do what that repo's CLAUDE.md does.

## Working with the owner

- The owner is a beginner at computers and speaks Korean. Answer in short, easy Korean; don't list file names or code terms.
- The owner wants every change live right away: commit and push straight to `main`, without creating branches or pull requests. GitHub Pages deploys `main` (root) within a minute or two.
- There is no in-app add, edit or delete. The owner sends a message, and Claude changes `data/teas.json` (and `photos/`).

## 한국어로 답하기
(원본: `witchveronica88/bookmark` 저장소 `KOREAN.md` · 2026-12-15 사용자가 모든 채팅에 적용)

한국어로 쓰는 답변(파일이나 문서로 따로 만드는 결과물은 빼고)과 작업 보고(중간 보고와 결과 보고)는 아래 규칙을 지킨다. 이 파일 맨 위의 '쉬운 한국어로 짧게, 파일 이름·코드 용어를 늘어놓지 않는다' 규칙이 먼저다. 그 밖의 다른 문체 지침과 부딪히면 이 규칙을 따른다.

기준 독자는 이 사이트의 주인인 사용자다. 사용자는 사이트가 다루는 분야(경제, 와인, 차, 한자, 영어처럼)의 표준 용어는 알거나 찾아볼 수 있다. 하지만 코딩과 사이트 관리는 모른다. 그리고 작업한 과정과 읽은 자료, 쓰는 쪽 머릿속의 중간 단계는 볼 수 없다. 이 독자가 답변만 한 번 읽고 뜻한 대로 이해해야 한다. 독자가 스스로 채워야 하는 빈 곳은 없애되, 글을 늘리거나 같은 말을 되풀이해서 채우지 않는다. 아래 규칙으로 판단이 서지 않으면 이 독자를 기준으로 정한다.

1. 질문에 대한 답(정의나 결론)을 첫 문장에 쓴다. 첫 문장에는 답만 담고, 조건과 근거, 예시는 그다음 문장에 쓴다. 첫 문장과 요약은 본문의 근거가 받쳐 주는 만큼만 단정한다.

2. 사이트가 다루는 분야에서 실제로 쓰는 용어를 쓴다(예: 감가상각, 상관계수, 이상치, 디캔팅, 발효). 한자어나 외래어라는 이유로 고유어로 바꾸거나 풀어 쓰지 않는다. 뜻이 정해진 서술어가 있으면 그것을 쓰고 은유 동사로 바꾸지 않는다('확산된다'를 '번진다'로, '억제한다'를 '누른다'로 쓰지 않는다). 판단 기준은 처음 보는 사람이 사전이나 검색으로 뜻을 확인할 수 있느냐다. 용어 앞에 같은 뜻을 풀어 쓴 말을 겹쳐 붙이지 않는다('값이 크게 벗어난 이상치'가 아니라 '이상치').
   다만 코딩과 사이트 관리 용어(커밋, 푸시, 배포, 브랜치, 토큰, 캐시, CSS 같은 말)는 쓰지 않는다. 사용자에게 보이는 일로 쓴다('main에 푸시했다'가 아니라 '사이트에 올렸다', '캐시 때문'이 아니라 '폰에 예전 화면이 남아 있어서').

3. 원어는 필요할 때 처음 한 번만 괄호로 붙인다. 업계 은어와 약어는 처음 나올 때 뜻을 밝힌다.

4. 작업 중에 내가 붙인 이름(기준·등급·단계·원칙의 이름)과 내부 표기(변수명, 파일명, 명령어, 태그, 커밋 번호)는 답변에 그대로 쓰지 않는다. 꼭 써야 하면 처음 나올 때 무엇을 가리키는지 밝힌다. 등급은 '사소한 오류'처럼 온전한 말로 쓴다.

5. 제목과 항목 이름은 표준 용어로 쓴다. 비유나 지어낸 말로 쓰지 않는다. 명사구로 줄여도 되지만, 줄인 말이 지어낸 말이면 안 된다. 본문에서도 은유나 뜻이 넓은 말 대신 그 말이 가리키는 실체를 쓴다.

6. 한 대상을 다른 이름으로 바꿔 부르지 않는다. 다만 대상이 분명하면 줄여 부르고('2분기 영업이익'을 한 번 쓴 뒤에는 '영업이익'), 같은 명사나 같은 문장 틀을 문장마다 되풀이하지 않는다.

7. 앞 문장과 주어나 대상이 바뀌면 주어와 목적어를 밝힌다. 조사를 빼고 명사만 늘어놓지 않는다. 괄호, 화살표, 가운뎃점으로 관계를 대신하지 않고, 굵은 표제나 쌍점 뒤에도 서술어를 갖춘 문장을 쓴다('(1안은 비용, 2안은 기간)'이 아니라 '1안은 비용이 적고, 2안은 기간이 짧다'). '모른다', '확인했다'처럼 대상이 필요한 말에는 무엇을 모르는지, 무엇을 확인했는지 쓴다. 할 일과 절차를 적을 때는 그 일을 내가 하는지 독자가 하는지 밝힌다.

8. 독자가 볼 수 없는 것으로 가리키지 않는다. 화면에 번호가 보이지 않는 목록의 '2번', 앞 대화에서 내가 정한 약칭이 그렇다. 가리키는 대상의 이름을 직접 쓴다.

9. 한 문장에 조건이나 꾸밈말을 여럿 접어 넣지 않고 문장을 나눈다. 번역투(~에 있어서, ~를 통해, ~하게 만든다)를 쓰지 않는다.

10. 결론에 이르는 인과와 근거의 단계를 건너뛰지 않고, 문장 사이의 관계(이유, 결과, 조건, 대조)를 연결어미나 잇는 말로 드러낸다. 결과가 조건에 따라 달라지면 어느 조건에서 어떻게 되는지 쓴다. 그 분야의 상식은 풀지 않는다. 모르는 단계나 이유는 지어내지 말고 모른다고 쓴다.

11. 빼도 독자가 얻는 정보가 줄지 않는 문장은 뺀다(구조만 알리는 문장, 사실 뒤에 의미를 덧붙이는 맺음, 본문을 되풀이하는 요약). 같은 사실은 가장 필요한 자리에 한 번만 쓴다.

12. 확인한 사실은 단정하고, 추정과 판단에는 유보를 한 번만 붙인다. 같은 판단의 확신 정도를 글 안에서 바꾸지 않는다. 개수를 말했으면 보여 주는 항목의 수와 맞춘다.

13. 작업 보고는 첫 문단에 결과를 쓰고, 독자가 정할 것이 있으면 있다고 밝힌다. 만든 것이 있으면 어디에 있는지(사이트 주소나 화면 위치) 적는다. 그다음에 독자가 확인하거나 정할 것, 하지 못한 것과 그 이유를 쓴다. 확인한 것과 추정한 것을 구분하고, 확인한 것에는 무엇을 어떤 방법으로 확인했는지 쓴다. 작업 과정은 독자의 판단에 필요한 것만 쓴다. 작업 목록과 중간 보고도 한국어로 쓴다.

14. 긴 작업 뒤의 보고는 보내기 전에 기준 독자의 자리에서 다시 읽고, 내가 붙인 이름, 코딩 용어, 조사가 빠진 구절, 건너뛴 단계, 되풀이한 문장을 고친다.

## Publishing changes

Browsers may keep the previous `index.html` for up to 10 minutes after a deploy (GitHub Pages sends `max-age=600`), while `data/*.json` is fetched fresh. So:
- When the shape of a data file changes, the new `index.html` must still read the old shape (prefer adding fields over renaming or removing them).
- Refreshing: browser pull-to-refresh is blocked (`overscroll-behavior: none`), so the app has its own: pulling down at the top past 72px reloads a fresh page (`?r=…`) and keeps the current bottom tab. Coming back to the app after more than a minute re-fetches `teas.json`, `notes.json`, `quiz.json` and `history.json` and redraws in place when something changed.
- Old copies of the app: on start and on coming back, the app fetches `index.html?v=…` (no-store) and compares its `<style>` and `<script>` with its own. If they differ it reloads a fresh page (at most once per 5 minutes, sessionStorage `tea-stale-reload`; never while a quiz is open). No version number to bump.
- Kept out of search engines (2027-01-01, the owner asked): keep the `robots` `noindex` line in the head of `index.html`. Anyone who has the address can still open the site.
- If loading fails, the app reloads itself once at a fresh URL (sessionStorage `tea-fresh-reload`), then shows the error screen with 다시 시도. 홈, 연대기, 기록 and 찻장 never wait on `notes.json`: if only the notes fail, 사전 says so, and 홈 leaves out what needs them. If only `history.json` fails, 연대기 says so. If only `quiz.json` fails, just the two quiz buttons are missing.

## Layout

- `index.html`: the whole app (CSS + vanilla JS, no build step). It loads `data/teas.json`, `data/notes.json`, `data/quiz.json` and `data/history.json` with `fetch`. Its last line loads `/hanja/2027/share.js` from the `witchveronica88/hanja` repo (see 오늘의 퀴즈).
- `data/teas.json`: every tea, with its drinking sessions inside. The source of truth.
- The 2027 plan page (`witchveronica88/hanja`, `2027/index.html`) also reads `data/teas.json`: each session's `date` and the tea's `name_ko` become 마신 차 on its calendar. If you move the file or rename these fields, change `LOGS` there too.
- `data/notes.json`: the dictionary (사전), 477 notes, one per line, in four kinds: `types` (다류), `teas` (차 이름), `regions` (산지), `basics` (개념). Each row is `[title, subtitle, summary, [aliases]]`: subtitle is the original name (Chinese characters, or English). `details.<kind>.<title>` holds `[label, text]` pairs. `images` holds the photos and `private` the ones only the owner sees (see Note photos). Titles and aliases are unique across all kinds. The kind only decides the labels, the links and the note's key (`teas:벽라춘`, used by quizzes and photos); it never shows on screen.
  - `menu` decides where a note is on screen: `[tab, [[group, ["kind:title", …, "#small label", …]], …]]`, one group per line, in the order shown. Every note is in it exactly once (`tools/check.py` checks). A new note needs its line in the kind and its place in `menu`.
- `photos/NNN.webp` and `photos/NNN-thumb.webp`: the photo for tea id NNN (3 digits). The opened tea shows the full photo; the thumb is only for the rows and should be mostly the wrapper or cake face (crop it tighter, even from another crop than the full photo). When the owner sends the wrapper and the dry leaf, put both side by side in the full photo. Crop other people out.
- `tools/add_photo.py <image> <id>`: makes the two webp files.
- `data/quiz.json`: the questions of 오늘의 퀴즈, one per line (see Quiz questions).
- `data/history.json`: the chronology (연대기), 103 rows in six eras, one row per line (see 연대기).
- `tools/check.py`: validates the four data files (field order, detail labels, unique names, photo addresses and licenses, quiz questions, order of the chronology). Run it before every commit; it must say `ok`.
- `tools/quiz.py`: checks quiz questions (`check.py` runs it), adds hand-written ones (`add`) and prints them (`show N M`).
- `manifest.webmanifest`, `icon.svg`, `icon-180.png`, `icon-512.png` (rounded), `icon-mask-512.png` (square, for Android's own icon shape): home-screen app. The icon is a tea sprout, one bud and two leaves, on a deep green.

## 입력 규칙 (Adding a tea or a session)

A record has two kinds of information: what the owner tells you (내 기록) and what you research (조사). Never mix them: research never goes into the owner's fields, and the owner's fields are never invented. If the owner didn't say it, leave it empty.

### What the owner sends

Only a photo is needed. The template (also in README.md):

```
사진: 포장이나 병차 앞면 (뒷면이 있으면 같이)
차 이름:
마신 날:
우린 양·물 온도·다기:
별점:
한줄평:
메모:
산 곳·무게·가격:
```

- Every tea the owner sends becomes a record in 기록. A photo sent with no words means the tea was drunk (the owner, 2026-12-31: "사진 그냥 주면 다 그냥 마신차로 기록하면 됨"): add one session dated the day it was sent (Korean time), with everything else empty, `status: "tasted"`, and don't ask. A tea named only as 소장 gets `sessions: []`, and the row shows the day it was added.
- 소장: the owner taps the small ★ icon on a tea row (see below), or says so in chat ("○○ 소장", "가지고 있어"). A marked tea gets a ★ in 기록 and shows in 찻장. Unmarked teas are `status: "tasted"` (기록 only).
- In-app ★ (the owner chose taps that sync across devices): every tea row (기록, 찻장, search) has a small ★ icon button at its right end (outline gray when not 소장, filled gold when 소장; tapping it does not open the row). It saves to the Cloudflare Worker `tearoom-stars` (https://tearoom-stars.witchveronica88.workers.dev/stars, `STAR_API` in `index.html`; Worker source in `tools/stars-worker.js`). It keeps one KV value `stars` = `{ "teaId": true|false }` in the KV namespace `tearoom-stars`. GET is public; POST `{id, on}` needs the password in the `x-pass` header, asked once per device with `prompt` and kept in localStorage `tea-star-pass`. The password is the Worker secret `PASS`: never write it in the repo or in a commit. A tap overrides `status`.
  - The account guards every workers.dev Worker with Cloudflare Access ("All Workers", owner's email only); each public Worker has its own Access app with a "Make this Worker public" bypass policy for everyone. `tearoom-stars` has one, so the app can reach it.
  - When the owner marks 소장 in chat, write the KV value through the Cloudflare API (read `stars`, set the id to true or false, write it back) rather than changing `status`, so taps and chat never disagree. A new tea the owner already keeps is added as `owned` and also gets `true` in the KV value. To see what is 소장, read the KV value or GET the URL.
  - The same Worker also serves the owner's private note photos (`GET /photo/<name>`, only with the right `x-pass`; see Note photos).
  - To change the Worker: edit `tools/stars-worker.js`, then upload it with the Workers scripts API, keeping the `STARS` KV binding and the `PASS` secret.
- A tea already recorded drunk again ("○○ 오늘 또 마심, 5g 95도, 별 4") → append one session to that tea's `sessions` and bump `updated_at`. Don't create a second tea.
- "다 마셨어" → `status: "finished"`, `remaining: ""`.
- Nothing is 소장 until the owner marks it. The owner said every tea photographed on 2026-11-30 was tasted only, and on 2026-12-11 asked to take the six 노반장 out of 찻장 as well, so every tea starts as `tasted` (기록 only).
- 부생반일 (a pu-erh maker): the owner asked to take maker facts and prices from their tea-note (witchveronica88/tea-note, 부생반일 시음노트: `window.__TEA_TASTINGS` in its `index.html`, one entry per tea with label, year, season, grade, price unit and price). Take only facts about the maker and its prices, in your own words; never copy class-note text or the owner's class tasting comments.
  - The owner keeps many 부생반일 고수차 and will fill 찻장 with them (said on 2026-12-30). When the owner names one without a photo, find it in that list: take the year and season from it, and `name` = `name_ko` until a wrapper photo comes. `weight_g` stays `null` (the list gives the unit the price is for, not the owner's package). If the list has the same tea in more than one year, ask which one. The list price goes into `buy_verdict` (`• 시세: 부생반일 100g 38만원(2024 봄 차)`), never into `price_krw` unless the owner says what they paid. Other years and grades of the same village make good `• 참고:` lines. Example: tea 24.
- If the photo's EXIF date is earlier than the day it was sent, use that date for the session and say so to the owner.
- Missing optional fields stay empty. Don't ask again for them.

### What you fill in

Read the wrapper first (name, year, maker, weight, mountain/region), including seals and handwritten labels. Then go to the producer's own website or shop (the owner asked for this every time): search for the maker or brand name, read its about page and the product page for this tea, and take the maker facts, product details and its price from there, naming the site in the price line. Only then research the rest: 특징, 시음 노트, 가격, 참고 (`info_notes`). Write plain "~다." sentences. Tasting notes (향 · 맛 · 여운) and tea facts (특징 · 참고) must always come from a fresh search, never from general knowledge (the owner asked for this): look for this exact product first (the producer's page, other shops selling the same tea), then read several tasting notes for the same kind of tea (at least three sources, in Korean, English and Chinese) and write one synthesis that keeps what the sources agree on and mentions notable differences ("시음기에 따라 …로도 적는다"). Say in `basis_note` what the synthesis is based on ("향·맛은 대우령 고산차 여러 시음기를 종합했으며, 이 차 자체가 아닌 같은 종류 차의 자료다."). When nothing reliable is found, leave the field empty and say so in the 특징 or to the owner; don't fill it from memory. Convert foreign prices to KRW and record the date in `exchange_rate_date`.

### Tea fields (in this order; `tools/check.py` enforces it)

Empty text is `""`, an unknown number is `null`.

| section | field | rule |
| --- | --- | --- |
| 포장 정보 | `id` | integer, next free id (`python3 tools/check.py` prints it) |
| | `name` | as printed on the wrapper (Chinese, English …) |
| | `name_ko` | Korean name, bold row title: `노반장 고수 생차`. `name` shows under it in gray |
| | `producer` | 생산자: the 차창 (factory), 농장 (farm), 다원 (tea garden), maker or brand, written like the wine log: Korean name, then the original in brackets when it has one: `진미다원(臻味茶苑)`, `오운산(OWOONSAN)`. From the package or the owner's label; `""` when unknown. Facts about the maker go in `info_notes` |
| | `tea_type` | `green` 녹차, `white` 백차, `yellow` 황차, `oolong` 우롱, `black` 홍차, `sheng` 생차, `shou` 숙차, `dark` 흑차, `blend` 재가공차 (꽃차 · 가향차 · 블렌드, the name the 사전 uses) |
| | `country`, `region` | Korean. `region` is the area or mountain, using 사전 names so they link: `운남 맹해 노반장` |
| | `cultivar` | cultivar or grade: `고수`, `단주`, `대홍포`, `우전` |
| | `year` | year and season as text: `2019`, `2023 봄`, or `""` |
| | `form` | `산차`, `병차`, `전차`, `타차`, `티백` … |
| | `weight_g` | package weight in grams (number) |
| | `photo_url`, `photo_thumbnail_url` | `photos/NNN.webp`, `photos/NNN-thumb.webp` |
| 내 기록 (owner) | `status` | `owned` (소장 ★: in 기록 and 찻장), `finished` (was 소장, now 다 마심: 찻장's 다 마신 차 card) or `tasted` (not kept: 기록 only) |
| | `remaining` | what's left, the owner's words: `반 편`, `약 50g`, or `""` |
| | `price_krw`, `purchase_place` | what the owner paid and where. A gift is `purchase_place: "선물"`, `price_krw: null`. The app works out the price per 100g from `price_krw` and `weight_g` |
| 조사 (research) | `features` | 특징: one or two sentences on what makes this tea itself |
| | `aroma`, `taste`, `finish` | 시음 노트 (향 · 맛 · 여운), one to three sentences each, no source talk inside |
| | `basis_note` | one sentence when the tasting text isn't for this exact tea/year |
| | `buy_verdict` | price lines, see 가격 규칙 |
| | `exchange_rate_date` | `YYYY-MM-DD` or `null` |
| | `info_notes` | `• ` lines, one fact each (maker, mountain, year, method, storage). Don't repeat the basic facts |
| | `sessions` | list of drinking sessions, oldest first (append new ones at the end; the index is part of the record's address) |
| system | `created_at`, `updated_at` | ISO timestamps. Bump `updated_at` on every edit |

### Session fields (all owner fields, in this order)

| field | rule |
| --- | --- |
| `date` | `YYYY-MM-DD`, required |
| `place` | where, short |
| `amount_g`, `water_temp` | numbers (g, ℃) or `null` |
| `teaware` | `개완`, `자사호` … (links to 사전) |
| `steeping` | time and number of steeps, the owner's words: `10초부터 5초씩, 8번` |
| `aroma`, `taste`, `liquor`, `leaves` | the owner's 향 · 맛 · 수색 · 엽저 notes |
| `rating` | stars × 2 (1–10) or `null` |
| `my_comment` | 한줄평, the owner's words |
| `personal_notes` | 메모: company, food, situation |

### Steps

1. `python3 tools/check.py` for the next id.
2. Crop the photo if needed, then `python3 tools/add_photo.py <image> <id>`.
3. Edit `data/teas.json` (sorted by `id`, 2-space indent, `ensure_ascii=False`). If the region has no 산지 note, add one (row + details) or an alias.
4. `python3 tools/check.py` must say `ok`; look at its warnings.
5. Commit the JSON and photos together and push to `main`.

Never paste base64 images into JSON or HTML.

## 가격 규칙

- The owner records a tea after buying it, so the record answers "how much is this tea worth", not "should I buy it".
- `buy_verdict` lines are all `• 이름: 내용` (name up to 6 characters).
- Line 1 is `• 적정가격: 국내 100g당 10만원 이하`: a short noun phrase, per 100g, always with 원. It is the only price shown up top, right after the owner's 구매.
- Everything else is 가격 근거, one price or one reason per line, starting with `• 시세: …` (what it sells for now). Foreign prices always carry KRW: `• 중국: 2,000위안, 약 40만원`. Names: `시세`, `국내`, a country, `직구`, `예상`, `참고`.
- No scores, ratings or reviews in prices (`tools/check.py` refuses them).
- A gift with no known price may skip 적정가격 and start with 시세.

## Checking the app

```sh
python3 -m http.server 8765   # then open http://localhost:8765/
```

`fetch` does not work from `file://`. Check at 360px (no sideways scroll), an 800px portrait tablet and a 1280px landscape screen, in light and dark mode, with no console errors.

## Design rules (디자인 규칙)

The owner thinks tea-note is the most systematic of their sites and asked on 2026-12-31 to bring its UI here where it fits. Taken from it: the single font, folding groups in 사전, the two-column fact table, marked search results with a pill per kind, the round 맨 위로 · 뒤로 buttons, headings outside the cards with a refresh icon, the sort menu on a gray chip. Only the UI: its class notes never come here.

The owner found the old vintage look (beige paper, double lines, red-brown) tacky and asked for a refined one on 2026-12-30: "너무 촌스러운거 같아. 세련되게 해주라". The look below replaced it. Don't bring back paper grain, double lines, outlined pills or tiny photos.

Text sizes, weights, spacing, tap areas and corners follow the 공통 뼈대 section above. In this site: the screen title is `--fs-xl` bold, headings on the green `--fs-l` bold (all Pretendard), row titles `--fs-m` bold, gray lines and labels `--fs-s` regular. Pair each size with its line-height token (`--lh-*`).

- Width: content is `--content-max` wide (720px; 760px from 768px wide), centered; phones fill the screen. The bottom tab bar is a full-width band with its buttons in the middle (up to 200px each).
- Tablet landscape (owner chose 시안 C on 2026-12-17): from 1100px wide in landscape, `--content-max` is 1200px, the search box and the list sit in a 440px left column, and an opened tea's or note's content shows in a fixed panel on the right, from the search box down to the tab bar (`top: 55px` is the height of the title row: change both together). The panel is never empty (2026-12-23): with nothing picked, the first row of the list is picked (`fillPanel`), and when every group of 사전 is folded, the first note of that tab shows in the panel only; the picked row can't be folded there, so list rows have no ＋/－. With no rows at all (an empty 찻장, a search with no hits) the list uses the full width. 홈 and 연대기 have no panel (`is-full`): 홈 has the quiz buttons and the text card on the left and the uncropped photo of Today’s Tea on the right (`.today-wall`, as tall as fits), 연대기 is one 760px column. Phone layout stays the same.
- Touch: anything tappable has a hit area of at least 44px (wider hidden padding is fine; the visible size can stay small).
- No explanation text on screen (no how-to sentences, captions or "검색 결과" lines). The one exception is the name of what a note photo shows (see Note photos). Titles, labels and buttons are complete words or noun phrases. Dates, sources and caveats go in a gray line only where needed.
- No repeated information: a count on a pill is not repeated, no heading repeats the picked pill.

### Colors (찻잎 초록)

A light background since 2026-12-31: the owner found the deep green page (#203a2d, chosen after the art and wine sites) too dark ("배경 너무 어두워 좀 밝게 해주라"). Don't go back to a dark page in light mode. The colors come from the 보성 note's photo of tea leaves (`Korea-Boseong-Green.tea-07.jpg`): the leaf in the sun (`--bg` #e6eee2, a clear pale green, never beige or yellowish), the deep leaf (`--pick-bg` #2f6b46) and the young bud (`--hl-bg` #dbe79f).

- `--bg` is the page, `--bar-bg` the bottom bar (white, with a thin line above it). Text directly on them uses `--on-bg` / `--on-bg-dim` (title, headings, sort menu, search box, pills, quiz title and score, loading and error screens). `--text`, `--dim`, `--accent` and the ones after them are for cards only.
- `--surface` is white (the owner found yellowish cards tiring to read). No borders and no shadows on cards; the green around them is the edge, so keep `--bg` clearly darker than white.
- The deep leaf green means "picked" or "press this first": the picked pill, 오늘의 퀴즈, 닫기 on the quiz result, 다시 시도. As text on the page (the selected bottom tab) it is `--mark`. The search box, other pills and 퀴즈 기록 are `--chip-bg`, a slightly darker green than the page, with no outline.
- The bud color (`--hl-bg`, `--hl-text`) is only behind found words in search.
- `--accent` (leaf green) is for links in text, right answers and bars. `--star` (the gold of brewed tea) is only for ★. `--tint` is the pale band behind an opened title. In the wide layout the picked row on the left is `--sel-bg` with `--sel-dim` for its gray text: it must be darker than the page, or a card with one tea disappears.
- Dark mode is the same idea at night: a dark green page (#1e2c24, made lighter on 2026-12-31 too), cards a step lighter, and the bud color as the picked color with dark text. Only colors change.
- The two `theme-color` metas and `manifest.webmanifest` repeat `--bg`: change them together. The home-screen icon keeps its own deep green (#203a2d).
- Every text must reach 4.5:1 against what is really behind it, in both modes (at the time of the change: 4.75 or more). Measure again when a color changes.

### Screen

- Title "나의 찻장" (renamed from "차 노트" on 2026-12-22 to match the bookmark and not mix up with tea-note) centered at the top (`.brand-row`), widely spaced, with nothing beside it. Not sticky.
- Search box under it on every tab ("차 · 산지 · 제다 · 다기 검색"). It searches everything at once. While there is a query, the pills become 전체 · 기록, the 사전 tabs and 연대기, those that have hits, with counts (`searchKind`). 전체 shows one group per tab with its heading; a single one shows just its card. 찻장 is a part of 기록, so it has no pill of its own. Spaces don't matter ("빙도노채" finds "빙도 노채"), and several words find what holds all of them ("부생반일 2024"); a match never runs across punctuation. Notes come in this order: same name, name contains it, one-line summary, details, words found apart (`noteMatchRank`). Found words get the bud color behind them (`hl`, `<mark>`), and when the name and gray line don't show the word, the row adds up to two lines of the text where it is, with its label (`pickSnip`). Rows open in place. Clearing the box or switching tabs ends the search.
- Shared with the wine repo: title row, search box (44px), pill row and the 58px bottom tab bar. Since 2026-12-30 this site differs in the details: no lines beside the title, pills look 36px tall (still 44px to tap), the bottom bar is full width. Colors and cards differ too.
- Bottom tabs (`TABS`): 홈 · 사전 · 연대기 · 찻장 · 기록 (the owner asked for 홈 first, 사전 next to it, and 연대기, on 2026-12-31). The selected tab changes only its color and weight. The app opens on 홈; each tab keeps its scroll position. A mark at the end of the address picks the tab (`HASH_TABS`: `#home`, `#notes`, `#history`, `#records`): the 2027 plan page links 티룸 to `#notes` and 마신 차 to `#records`. The mark is taken off the address right away.
- The phone's back button (2026-12-23): changing the tab, tapping a tea or 사전 name that jumps elsewhere, opening a quiz window and opening a photo each add one browser-history entry (`step`, `here`, `showState`). Back brings back the previous screen as it was (tab, search text, open row, scroll) or closes the photo; from the first screen it leaves the app. Opening and folding rows and picking pills add nothing. Any new way of moving between screens must go through `step`. After a jump to a row, `holdPlace` keeps it in place for four seconds while late fonts change line breaks above it.
- Round 44px buttons at the bottom right (`.float-buttons`): 맨 위로 once the page is scrolled past 800px, 뒤로 after jumping to a tea or note through a name in a text or from the quiz (`jumped`), and 퀴즈로 돌아가기 left of it after leaving a quiz window for a note (`quizAt`). Tapping the bottom tab one is already on also goes to the top.

### Groups and rows (묶음과 줄)

- A sticky pill row under the search box (`--stick` 60px: 8 + 44 + 8, as in the wine log), scrollable sideways, fading out at both ends; the selected pill is scrolled into view.
- A group (`groupHTML`) is a heading on the green and one white card (`.fold-card`, radius 12px) under it. 24px plus the heading line's own space between groups, so about 34px from a card to the next heading (the owner wanted the 시음일 clearly apart). The sort menu (a chip in `--chip-bg`) sits at the right end of the first heading line. A list with no heading is just the card.
- 사전 folds by group, like tea-note's contents list: one card, a 56px row per group (녹차 33 ⌄), all folded at first. Opening one shows its notes right there, with small gray labels (중국 · 한국 · 일본) where the group needs them, and the group row sticks under the tab row. Above the card "노트 147개" and "전체 펼치기" / "전체 접기". Opened groups are remembered until the app closes (`openGroups`); jumping to a note opens its group.
- Rows are split by thin lines that start where the text starts, not under the photo.
- Tapping a row opens it in place; one item open at a time per tab. Opened: the title row gets `--tint` and sticks under the pill row, with － at its top right. Inner ＋ rows open independently and stick under the item row on white; their content is not indented.
- Rows with a photo have 16px above and below and 16px between photo and text, the same as the book rows of 나의 책장 and 독서모임 (2026-12-30, the owner found 8px too dense: "지금 너무 촘촘한 느낌이야"). Don't tighten them to fit more teas on a screen. A tea row is 88px for two lines, with a 44×56 photo (8px corners), `name_ko` (bold) and one gray line (다류 · 연도 · 생산자 without the bracketed original, or 산지 when the maker is unknown). A note row is 80px with a 48px photo. One-line ＋ rows are 52px (12px above and below). At the right end only the ★, in the middle; when the row has a date (or － when opened) that goes on top and the ★ below. No ＋: the row itself is the button. `name` (the package name) shows only in an opened row. The row and the ★ sit in `.tea-head`, which is what sticks when opened. Only while the star store can't be reached does a 소장 tea show a plain ★ after its name instead.
- A tea with no photo shows a cup seen from above in the color of its brew (`liquors`, by 다류). No other colored marks for 다류: the owner's wine log has none either.

### Opened content (펼친 내용의 공통 서식)

- Photo first, across the full card width: teas 340px tall (400px from 768px, 360px in landscape), notes by their own ratio up to 440px (480px, 360px in landscape). A photo close to the box's shape fills it (`fitPhoto`, `.fills`); a very different one is shown whole, over a blurred copy of itself (`backdropStyle`). Tap → the whole photo on a dark screen.
- Label column: label in a 64px left column (`--fs-s` gray), content on the right in `--fs-m`; text items 16px apart (`.text-items`), price lines 8px apart (`.facts`). No boxes, no dividers.
- Basic facts of a tea or a session are a two-column table with thin lines (`factGridHTML`): the label in gray above, the value under it. A long value takes the whole row; short ones are paired by pulling the next short one forward.
- Choose spacing by role (2026-12-22 and again 2026-12-30, the owner found it too cramped): 16px inside cards and opened content, 16px or more between different groups (card → card), 4–8px between lines of one group (up to 12px for paragraphs and bullets). When in doubt take the larger step.
- Spacing: 24px between the parts of an opened tea (photo → 내 평가 → facts → text → inner rows), 16px in an opened note. Ending in text → 16px bottom. Ending in a list of rows (inner ＋ rows) → no extra bottom space.
- Names of 사전 notes inside any text are shown in accent color only (no bold) and open the note (`linkAllNotes`): longer name wins (also over a shorter name inside it), a note never links to itself, each note once per block, names under two characters never match, and a two-character name is skipped when a letter comes right before it. Never add an alias that is also an ordinary word or part of one (차이, 집게, 경매): it would turn accent-colored everywhere. 다류 and 산지 facts use their own one-kind matching.

### 홈

Made on 2026-12-31 after tea-note's home. In order, skipping what has nothing to show (`homeBodyHTML`):
- A sprout in a circle above the title, and a bigger white search box (56px, corners 16px). While searching the sprout goes away.
- 오늘의 퀴즈 · 퀴즈 기록 (see 오늘의 퀴즈).
- Today’s Tea (`todayCardHTML`; called 오늘의 차 상식 until 2026-12-31), the same shape as Today’s Wine: heading with a refresh icon (다른 노트) → photo (16:9) → name · gray line · one-line summary · photo credit → "사전에서 보기 →", which opens the note in 사전. One note a day from the notes that have a photo, in a fixed shuffled order (`pickToday`), so none comes back until all have been shown. A screen left open turns to the new day by itself (`turnDay`).

The owner wants only one card on the home of these sites (2026-12-31: too much material to see it all anyway; 2027-01-01: "와인이나 티룸도 있고 today's 방식으로 해줘"): Today’s Art · Classic · History · Wine · Tea. Do not add other cards here. What used to be here (이어서 보기, 오늘의 연대기, 최근 기록) was taken out; 연대기 and 기록 have their own tabs.

### 연대기

The owner asked for it on 2026-12-31, with the general East and West rows of tea-note's 연대기 as the starting point (the rows with `data-side`, never the class rows) and its design. The facts were checked again and every sentence written anew.
- What goes in: tea history anyone may know, mostly the West (`서양`) and Western tea and teaware brands (`브랜드`); from Asia (`동양`) only the turning points. No pu-erh history: it stays in tea-note.
- `data/history.json`: `eras`, each `name`, `years` (`1834~1900`, `~1500`, `1980~현재`), `intro` and `rows`. A row is `[year, side, text, source]`, oldest first. The source says where the fact was checked and never shows on screen.
- Year forms (`tools/check.py`): `1706년`, `기원전 2737년`, `1839~1842년`, `1840년경`, `17세기`, `10세기 후반`, `1980년대`, `2019년 12월`, `1998년 6월 29일`. A century or decade sits where it starts.
- Text: one to three "~다." sentences in the present tense, original names once in brackets. Only facts found in a museum, a public body, the company's own history or two sources that agree; when years differ, write 경 or leave it out; a legend or a doubtful story says so ("~라고 전한다").
- Screen (`historyBodyHTML`): three checks (서양 · 브랜드 · 동양, all on at first; turning off the last one turns all on), a sticky pill row with the eras (the one in view is picked, `markEra`), then for each era a white card with name, years and intro, and its rows on a line with dots: dark for 서양, leaf green for 브랜드, a ring for 동양, with the same word in gray beside the year. Names of 사전 notes link once per era.

### 기록

- Every tea, one row each, newest first by its 시음일: the last day it was drunk, or the day it was added when never drunk. In 최근 순 each 시음일 is its own group (the owner wanted the days set apart), with the day as its heading ("12월 11일"; "2025년 12월 20일" for another year) and no date in the rows. 이름 순 is one group per year ("2026년"), 별점 높은 순 one group with no heading. The first heading line holds the sort menu (최근 순 · 별점 높은 순 (once any rating exists) · 이름 순).
- Pills (the owner asked for them at the top): 전체, then the 다류 that have a tea, in a fixed order with counts (녹차 · 백차 · 황차 · 우롱 · 홍차 · 생차 · 숙차 · 흑차 · 재가공차). A 다류 with no tea yet has no pill (as in the wine log).
- Row date: none in 최근 순 (the heading says the day), month.day in 이름 순, 26.10.5 in 별점 높은 순.

### 찻장

- Only 소장 teas: one card of `owned` teas with the sort menu (최근 들인 순 · 최근 마신 순 · 이름 순), and below it a group headed "다 마신 차" for `finished`. Pills: the same 다류 pills as 기록. An empty 찻장 shows only an empty card.

### Opened tea (same in 기록, 찻장 and search)

In order, skipping parts with no data:
1. Photo (tap → full-screen lightbox with pinch zoom).
2. 내 평가: the latest session's ★ rating (`--fs-xl` bold) and 한줄평 on one line.
3. Facts: 구매 (price with 100g당 · place) · 적정가격 · 생산자 · 다류 · 산지 · 품종 · 연도 · 무게 · 남은 양 (소장) or 소장 다 마심 (no 보유 중 text: the row's ★ shows it) · 시음일 (all the days it was drunk, newest first, or the day it was added when never drunk). `form` stays in the data and search but is not shown (the owner didn't need it).
4. 특징, then 참고: the `info_notes` bullets in the same label column, right at the bottom of the main info (the owner didn't want a separate 조사 메모 row).
5. Inner ＋ rows: one "내 기록" row per session that has more than a date (gray date beside the title; inside: ★ and 한줄평 when there are several sessions, facts 장소 · 양 · 물 온도 · 다기 · 우림, text items 향 · 맛 · 수색 · 엽저 · 메모), newest first → 가격 근거 → 시음 노트.
- 가격 근거: the `buy_verdict` lines after 적정가격 in label-column format, then a gray "YYYY.MM.DD 환율 기준" line.
- Each tab keeps its own open tea; switching tabs closes the inner rows.

### 사전

The owner asked for a big dictionary like the wine log's, with everything about tea and many photos (2026-12-24).

- Seven tabs in one panel that always fits the screen (`.seg`, no counts): 차 · 산지 · 차나무 · 제다 · 마시기 · 다기 · 문화. The owner found the earlier twelve pills (다류 · 차 이름 · 산지 · 품종 · 만들기 …) unsystematic and approved this on 2026-12-31. Keep its rules:
  - A tab answers one question: which tea, where from, what plant, how it is made, how to drink it, with what, and the story around it. Don't add a tab for a handful of notes; make a group.
  - 차 is grouped by 다류 only, never by country; the note on the 다류 comes first, then countries as small labels. Teas whose 다류 isn't settled (한국의 떡차와 발효차) have their own group instead of being forced into one.
  - 보이차 is one group with 생차 and 숙차 in it. Its mountains are in 산지, its trees (고수차 · 단주) in 차나무, its history in 문화, its factories under 문화 › 아시아의 차창과 브랜드.
  - 산지 goes by country and area; 운남 is split into 맹해, 이무와 고육대차산, 임창과 대리, 보이시.
  - Brands are two groups in 문화 (2027-01-02): 서양의 차 브랜드 (영국 · 프랑스 · 독일과 덴마크 · 미국) and 아시아의 차창과 브랜드. Teaware brands (웨지우드, 로열 코펜하겐) are in 다기 › 서양 다기. Every brand in 연대기 that people can still buy has a note.
  - Inside a group the general note comes first. A group over about 15 notes gets small labels.
- A collapsed note shows a 48px photo (a sprout drawing when it has none), its name (bold) and under it a gray line: subtitle · "기록 n개" when teas match, with ＋ on the right.
- Opened: the photo with its credit, up to three more small photos (tap → full screen with name and credit), summary as the first label item (특징 for 다류 · 차 이름 · 산지, 뜻 for 개념), then the details, then the matching teas (notes on a 다류, a tea, a 산지 or a 품종), full card width, newest first: the row date (gray) and the tea name in accent (★ when 소장); tapping opens it in 기록.
- Detail labels (`tools/check.py` enforces them): 다류 만들기 · 맛 · 우리기 · 대표 · 정보 · 주의; 차 이름 산지 · 만들기 · 맛 · 우리기 · 정보; 산지 환경 · 차 · 정보; 개념 종류 · 설명 · 방법 · 정보. Don't reuse 특징 or 뜻. One or two plain "~다." sentences each.
- Write only what you are sure of: check facts in public sources and write in your own words; when sources differ, say so or leave it out. Class handouts forbid copying and sharing: use them only to see which topics matter, never copy their text, tables, pictures or handwriting.
- Every region in `teas.json` should link: add a note, or an alias for a different spelling. Don't add an alias that names a wider area than the note.

### 오늘의 퀴즈

The owner asked for the wine log's quiz here (2026-12-24). Same shape and same way of working as in `witchveronica88/wine`; when one changes, the other should too (the wine repo has its own chat). The review rule and the two buttons in 퀴즈 기록 below (2026-12-31) are the same on all seven quiz sites (history, classic, wine, art, valley, tea-note, tearoom): change them together, and `share.js` in the hanja repo with them.

- At the top of 홈, under the search box (hidden while searching): two half-width buttons (`quizButtonsHTML`). 오늘의 퀴즈 has the picked-pill colors and says "5문제" → "이어서 풀기 2 / 5" → "4 / 5 정답" (then a quiet button with ✓). 퀴즈 기록 says "틀린 문제 3개", "푼 문제 5개", "지난 퀴즈 2일" (only closed questions answered so far) or "기록 없음".
- A button opens a full-screen window (`#quiz-sheet`), one browser-history entry: back, 닫기 or Esc closes only the window. Tapping a source, a wrong option that has a note, or a question in 퀴즈 기록 opens that note in 사전; back then brings the window back as it was (`showQuiz`, `quizHere`).
- 퀴즈로 돌아가기 (2026-12-31, the owner asked for it on classic first, then on all seven quiz sites; change them together): in a note opened from a quiz window, a round green button shows at the bottom right, left of 뒤로. No text, only the icon of the 홈 button it came from (오늘의 퀴즈, or 퀴즈 기록). One tap goes straight back to that window, however many screens later, with the same explanation and scroll. It is gone once a window is opened from 홈. Every history entry carries its number (`n`, `historyAt`) and `quizAt` keeps the window's number, so a new `history.pushState` for a screen must set it too.
- Five a day (`quizToday`, `quizPick`): up to 3 reviews that are due ("복습" badge), the least known first (`quizByNeed`: wrong ones, then those answered right once, then by how long they have waited), then new ones, easy first (all of level 1 before level 2), spread over 다류 · 차 이름 · 산지 · 개념, never two from one note in a day. The day's five are fixed when 홈 is first opened that day; closing mid-way resumes at the first unanswered one. A window left open past midnight finishes its own day. When the new questions run out, all five are reviews. The owner wants reviews inside the daily five, not as a separate quiz ("복습만 따로 만들면 안할거같아").
- When a question of the day gets closed before it was answered, only its place is filled again; answered ones stay. The pick depends only on the date, the records and what is already in the day, so connected devices fill it with the same questions. Keep it that way, and after changing it test two devices with `/hanja/2027/share.js`.
- Questions repeat forever; none ever graduates (the owner, 2026-12-31: "계속해서 반복하는게 이 퀴즈의 핵심이야"). Wrong → back the next day, then each right answer in a row → 7, 30, 90, 180 days later, and every 180 days after that. Right at first sight → 30 days (`QUIZ_GAPS`, `QUIZ_FIRST`). Shorter gaps make reviews pile up faster than three a day can clear. `share.js` counts the records again with the same gaps, which it gets from `window.P27quiz` (`gaps`, `first`). No "알았어요" buttons, no settings, no how-to text.
- On screen: one bold question and four options in two columns, or one per row when an option is longer than 10 characters (`is-long`).
- After answering: ✓ and accent on the right option, a line through the picked wrong one, "정답" / "오답" with the explanation and its source as a link, then "다른 보기": each wrong option with the reason it is wrong, or its note's one-line summary (the picked one first, "고른 답"). The question number comes last.
- More questions by choice: at the top of 퀴즈 기록 are 새 문제 풀기 ("346개 남음") and 복습 풀기 ("3개 대기", or "없음" and not tappable). Each opens a window of its own (`quizOpen` "more", one history entry on top of 퀴즈 기록) with five questions of that kind, and the result has 더 풀기 for five more. Today's own five are never in it. These answers carry `x: 1` in the log: they count for the review dates, 정답률 and 틀린 문제, but not for the day's score, the streak or the 2027 check.
- 퀴즈 기록: the two buttons → 최근 7일 with 연속 N일 → 푼 · 맞힌 · 틀린 문제 (each question once, by its last answer) → from 10 answers on 정답률, 분야별 정답률, 많이 틀린 단원 (up to 3) → 지난 퀴즈 by day (the last 14 days, older ones 30 at a time with 더 보기; "추가 5개" for the questions solved by choice) → 틀린 문제 (last answer wrong; one right answer takes it off). Nothing is ever deleted. Closed questions show only in 지난 퀴즈.
- Records live in the browser under `tearoom-quiz-rec-v1`, `-day-v1`, `-log-v1`, in the shape the history, classic, art, valley and tea-note quizzes share (only wine's differs). On devices the owner connected in 2027 계획, `share.js` keeps them the same everywhere: `quizSyncStart` gives it `window.P27quiz` with the box name `tearoom`. Other browsers send nothing. If the names or the shape change, `share.js` must still understand them. The 2027 plan page (hanja repo, 📅 2027 chat) reads `-log-v1` too.

### Quiz questions (`data/quiz.json`)

On 2026-12-30 the owner had every question written again after a guideline worked out on the wine quiz. The 755 older ones (made from note sentences) are closed; the hand-written ones start at 756. The goal: reading only the question and the four options, one knows what is asked and can think the answer out.

- Writing the question
  - One sentence, the way a person asks, ending in "~까요?". Prefer "왜 ~까요?" to "~까닭은 무엇일까요?".
  - No blanks, no "이 설명에 맞는 ○○", no note sentences cut up, nothing generated in bulk.
  - About half should ask why, how, what a word means or what to do ("이럴 때 어떻게"). When asking for a name, put a clue in the question.
  - Only things worth knowing. Not every note needs a question; don't ask trifles to fill a number.
  - The answer must not show in the question, and a hard word gets a short gloss.
- Options and explanation
  - Four options, one right: the same kind, short and alike in length (up to 26 characters). Check each wrong one against the other notes so that it is not true as well.
  - `why`: one or two plain "~다." sentences on why the answer is right. `more`: one line for each wrong option. An option that is a note's name may go without: its one-line summary is shown.
  - Facts come from the site's notes; `note` + `item` is the source, shown as a link. General knowledge only when it is certain. Never change a note to fit a question.
- `level`: 1 can be thought out or is widely known · 2 needs some reading · 3 rare names and background stories.
- `id` is permanent (the owner says "퀴즈 800번", and records use it): never renumber or reuse one, never delete a question. To drop one, add `"closed": true`.
- To add: write a text file in the shape shown at the top of `tools/quiz.py` and run `python3 tools/quiz.py add new.txt` (it numbers, shuffles and refuses bad ones). `todo` lists notes without a question, `show N M` prints questions.
- Before publishing: print only the questions and options and read them all, rewriting anything vague; compare answers and explanations with the notes; check the spelling; draw every question at 360px, on a tablet and in dark mode.
- `seen` is a stamp of the source text. After editing a note, `tools/check.py` names the questions made from it: read them with `show`, correct what no longer agrees, then `python3 tools/quiz.py seen N`.

### Note photos (노트 사진)

- `images` in `data/notes.json` is `{ "kind:title": { "url", "credit", "ratio", "caption"?, "focus"?, "small"?, "more"? } }`. `more` holds up to three extra photos with the same fields (no `focus`, no `more`).
  - `url`: a Wikimedia Commons hotlink, the 500px thumb on `thumb.wikimedia.org`. The app makes the 250px (lists) and 960px (full screen, today card, tablets) addresses from it. `"small": true` when the original is 960px wide or less, because then there is no 960px version.
  - A photo from anywhere else is kept as a file: `photos/notes/<name>.webp` (960px wide), with `page` (address of the original) and `site` (its name, shown as the link). Example: 이목과 다부.
  - `credit`: `Artist, License` from the file's extmetadata. The app adds a link to the file page.
  - `ratio`: width ÷ height. `focus`: `"x% y%"` when the middle is not the subject; the square list photo and the tall today-card crop both use it.
  - `caption`: a short noun phrase naming what the photo shows, only when that is not simply the note's title. No how-to text, no guesses: read the file's description and look at the photo itself first.
- Only CC0, public domain, CC BY, CC BY-SA and, since the owner allowed it on 2026-12-30, KOGL Type 1 (written `EBS, 공공누리 제1유형`). Not KOGL Type 2–4, FAL, GFDL-only, GPL or "Attribution" files. The owner doesn't care about sources and thinks of the site as theirs alone, but it is public, so the credit line stays on every photo. Otherwise the same as the wine log: no person as the subject, except old portraits in a note about that person and old public-domain pictures as an extra photo. A wrong photo is worse than none: leave the sprout drawing. When nothing on Wikimedia fits, ask 뮤즈 through the owner's Google Doc "AI_작업장" (the owner switched to this on 2026-12-31): open the doc fresh, write the request in its 나의 찻장 section in the doc's own format, and tell the owner to say "ㄱㄱ" to 뮤즈. Take the photo rules and the answer format from `MUSE.md` (next item). Only when you can't open or edit the doc, write the request in your reply as a code block to paste.
- Private photos (2027-01-02): for seven teas with no free photo (뇌원차, 몽정감로, 여산운무, 고저자순, 우화차, 와코차, 공미) Pickle, another AI, found photos from news, Baidu Baike and shops. The owner said "그냥써 나 공유안해 내가볾거여". The site is public, so they show only to the owner: never put such a file in this repo or on a public address.
  - The files are webp (up to 960px wide) in the KV namespace `tearoom-stars` under `photo:<name>`, written through the Cloudflare API. `private` in `data/notes.json` holds `{ "kind:title": { "photo": "<name>", "ratio", "site", "page", "caption"?, "focus"? } }`: `site` and `page` name and link the original, and there is no `credit`.
  - The app fetches them with the ★ password saved on the device (`tea-star-pass`, `loadPrivatePhotos`) and then treats them like any other photo. Without it an opened note has a 사진 보기 button, which asks for the password once. Today’s Tea never picks these notes.
  - Look for a free photo first; use this only when the owner hands over photos that can't be public. When a free one turns up, move the note to `images` and delete the KV value. A changed photo needs a new name (devices keep the old one for 30 days).
- `MUSE.md` is the guide the owner gives Muse (Meta AI) for the notes without a photo: what to look for, search words, license rules and the format of the answer. Muse only makes a list and changes no files. In the "AI_작업장" request, ask for that list as a file in a new folder inside the Google Drive folder 「뮤즈」. When the owner says "ㄱㄱ" or "다 했대" about a '대기' request, or pastes the list here, open every page yourself and check the photo, author and license before adding it. When a note gets its photo, take its row out of `MUSE.md`; when the list is done, set the request in the doc to '완료' and note the result. It lists apart the notes Muse already looked for in vain: don't send the owner to Muse for those again; their own photos of the tea are the better way.
- A brand note needs a photo where the brand's name or its own product can be seen: its shop, a tin, an old sign. The photos another AI gathered in the Drive folder 「서양 차 브랜드 정리」 are not that, and the owner said to leave them out (2027-01-02).
- Look at every new photo at full size before adding it (labels, shop shelves and backgrounds too), and at both crops.
- A photo that fails to load is asked for twice more (`retryImage`); then a list photo turns into the sprout, an extra photo goes away, and the today card falls back to the 500px photo, then to text only.

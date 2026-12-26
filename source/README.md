# 만드는 자료와 도구

앱은 저장소 맨 위에 있는 파일들이고, 이 폴더는 그 앱을 만드는 재료입니다. 맨 위의 `index.html`이나 `g*.json`을 직접 고치지 마세요. 다음에 만들 때 덮어씁니다.

## 고치는 순서
1. `bash source/setup.sh` : 공개 자료를 내려받습니다(처음 한 번, 약 120MB).
2. 고칩니다.
   - 단어, 예문, 암기법, 어원: `build/<급수>.txt` (쓰는 규칙은 `build/GUIDE.md`, `build/GUIDE2.md`) → `cd source/build && python3 -I build.py <급수>`
   - 부수편(이름, 설명, 그림, 보여 줄 글자): `build/busu.txt` → `cd source/build && python3 busu.py <makemeahanzi의 dictionary.txt>` (글자마다 부수에 해당하는 획도 여기서 뽑습니다)
   - 설명 영상(그림, 문장, 옛 모양): `build/film.js` → `cd source/build && node film.js` (`site/film-g8.json`을 만듭니다. 7급Ⅱ는 `film-g72.js`, 7급은 `film-g7.js`, 6급Ⅱ는 `film-g62.js`, 6급은 `film-g6.js`. 다른 급수를 더하면 `patch.py`의 `FILMS`에도 적습니다)
   - 영상 목소리: 문장을 고친 뒤 `python3 voice.py g8 <모델 폴더>` (바뀐 문장만 다시 읽습니다. 받는 곳은 파일 첫머리에 있음)
   - 화면과 동작: `build/patch.py` (`build/v1.html`에 차례로 덧대어 `site/index.html`을 만듭니다)
   - 공부 친구(먹방울, 범이, 곰쌤) 그림: `pal/*.js` → `node source/pal/draw.js`
   - 설치, 새 버전 알림, 기록 내보내기: `pwa-src/`
3. `bash source/build/publish.sh` : 만들고, 시험하고, 통과하면 맨 위로 복사합니다. Python 3, Node, Playwright(Chromium)가 필요합니다.
4. commit 후 push하면 몇 분 안에 배포됩니다.

급수 이름: g8 g72(7급Ⅱ) g7 g62 g6 g52 g5 g42 g4 g32 g3 g2

다음에 할 일은 `TODO.md`에 적어 둡니다.

## 지킬 것
- 기록 저장 이름(`hanja-<급수>-v1`, `hanja-pos-<급수>`, `hanja-level`, 복습한 날 `hanja-days`, 오늘의 복습 목록 `hanja-rev`(날마다 새로 시작), 공부 친구 `hanja-pal`, 부수편 `hanja-busu-v1`, `hanja-pos-busu`, 첫 안내 `hanja-busu-hi`, 영상 소리 `hanja-film-sound`)을 바꾸면 쓰던 사람의 기록이 사라집니다.
- `sw.js`의 파일 목록은 `pwa.py`가 만듭니다. 맨 위 파일을 따로 고치면 목록과 어긋나 새 버전이 설치되지 않습니다.

## 시험
- `test2.js <급수…>` 카드, 퀴즈, 모의시험 전체 / `opts.js <급수…>` 보기 4개 확인 / `lap.js <급수…>` 글자 겹침 / `phone.js` 화면 크기별 / `pen.js` 붓글씨 자료가 없는 글자 / `due.js` 오늘 복습 안내 / `pal.js` 공부 친구 / `busu.js` 부수편 / `filmtest.js` 설명 영상(`shots`를 붙이면 장면 그림 저장) / `pwatest.js` 설치, 오프라인, 새 버전, 기록 옮기기
- 시험은 친구 없는 기본 화면으로 돕니다. 앞에 `PAL=meok`(beom, gom)을 붙이면 친구 화면을 시험합니다.
- 앞에 `APP=pwa`를 붙이면 설치용 앱을 시험합니다.

## 재료 출처 (`setup.sh`가 내려받음)
- 영상 목소리: Supertonic 3(코드 MIT, 모델 OpenRAIL-M. 기계가 만든 소리임을 앱에 밝힘)
- 배정한자: rycont/hanja-grade-dataset
- 획순: hanzi-writer-data(Make Me a Hanzi, Arphic Public License), KanjiVG(CC BY-SA 3.0)
- 단어 대조용 목록: libhangul hanja.txt(BSD)
- 글꼴: IBM Plex Sans KR, Noto Serif KR, Jua(SIL OFL)

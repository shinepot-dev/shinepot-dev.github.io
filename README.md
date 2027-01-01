# www.shinepot.com

첫 화면(games / tools)과 앱 목록 페이지. HTML은 `apps.json`으로 만들어지므로 직접 고치지 않는다.

## 앱 추가

1. `apps.json`의 `games` 또는 `tools` 맨 위에 항목을 넣는다.
   - `slug`: 소개 페이지 저장소 이름에서 `-site`를 뺀 것. 페이지가 다른 곳에 있으면 `url`, `support`, `privacy`에 전체 주소를 쓴다.
   - `name`, `desc`: `en`과 `ko` 모두. `platforms`: 예) `"Mac, iPhone, iPad"`
   - `appId`: App Store Connect의 앱 번호(숫자). 심사 중인 앱에 넣어 두면 출시를 자동으로 알아챈다.
   - `store`: **출시된 앱에만** 넣는다. 예) `{"App Store": "https://apps.apple.com/app/id…", "Mac App Store": "…"}`. 이 값이 있으면 "출시 중"(스토어 버튼 포함), 없으면 "출시 예정"에 나온다. 심사 중이면 넣지 않는다.
   - 대표 화면이 있으면 `"shot": true`, 없으면 배경색 두 개 `"colors": ["#…", "#…"]`
2. 그림을 `img/`에 넣는다: `<slug>.png`(아이콘 256px), `<slug>-shot.jpg`(대표 화면, 폭 1100px, 16:9에 가깝게).
3. `./publish.sh "Add <앱 이름>"` — 만들고, 모든 앱 페이지가 열리는지 확인하고, 게시한다. 안 열리는 페이지가 있으면 게시하지 않는다.

## 앱이 출시되면

`.github/workflows/check-releases.yml`이 매일 오전 9시 17분쯤(한국 시간) `check_releases.py`로 App Store를 확인한다. `appId`가 있고 `store`가 없는 앱이 스토어에 나와 있으면 `store`를 넣고 게시해서 "출시 중"으로 옮긴다.

- 바로 옮기려면: `gh workflow run check-releases.yml -R shinepot-dev/shinepot-dev.github.io`
- App Store가 아닌 곳에 출시하거나 Mac 앱이 따로 등록된 앱은 `store`를 직접 넣고 `./publish.sh "Release <앱 이름>"`.

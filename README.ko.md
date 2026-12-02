<p align="center">
  <img src="assets/banner.png" alt="ui-comparison" width="100%">
</p>

<p align="center"><a href="README.md">English</a> · <b>한국어</b></p>

# ui-comparison

**UI 변경 전후를 AS-IS / TO-BE PNG 한 장으로 보여 줍니다.**

## 어떤 스킬인가요

웹, 모바일, 데스크톱 화면 두 버전을 비교하는 에이전트 스킬입니다. 커밋이나 PR에서 관련 캡처를 찾을 수도 있고, 가지고 있는 이미지로 바로 합성할 수도 있습니다.

## 왜 만들었나요

PR에는 상태별 캡처가 따로 붙는 경우가 많습니다. 기능이 추가되면서 화면 수 자체가 달라지기도 합니다. 한 장에 두 흐름을 담으면 첨부를 하나씩 열지 않아도 순서대로 볼 수 있습니다.

## 하는 일

- 변경 전 화면은 왼쪽, 변경 후 화면은 오른쪽에 배치합니다.
- 각 그룹 안에서 입력한 순서와 스크린샷의 가로세로 비율을 유지합니다.
- 캡처가 필요하면 해당 프로젝트의 기존 촬영 경로를 사용합니다.
- PNG를 로컬에 저장하고 기존 파일을 보호합니다.

## 예시

알림 설정 폼의 두 버전을 Chromium에서 같은 화면 크기로 캡처했습니다. 두 화면의 설정값은 같습니다. [예시 화면 소스](examples/settings.html) · [변경 전 캡처](examples/before.png) · [변경 후 캡처](examples/after.png)

![알림 설정 화면의 변경 전후 비교](examples/comparison.png)

## 필요한 도구

Python 3와 Pillow 10.1 이상이 필요합니다. 한글처럼 ASCII에 포함되지 않는 문자는 해당 글자가 있는 로컬 글꼴 파일을 `--font`로 지정하세요. GitHub CI 결과물을 받을 때는 GitHub CLI를 사용할 수 있습니다.

## 설치

로컬 합성 도구와 예시를 쓰려면 저장소를 복제합니다.

```sh
git clone https://github.com/nathankim0/ui-comparison.git
cd ui-comparison
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install 'Pillow>=10.1'
```

Claude Code에서는 마켓플레이스를 추가하고 플러그인을 설치합니다.

```sh
claude plugin marketplace add nathankim0/ui-comparison
claude plugin install ui-comparison@ui-comparison
```

Codex에서는 복제한 저장소에서 개인 스킬 폴더로 복사합니다.

```sh
mkdir -p ~/.agents/skills
cp -R skills/ui-comparison ~/.agents/skills/
```

에이전트가 사용하는 Python 환경에도 Pillow가 필요합니다.

## 사용

Claude Code에서는 `/ui-comparison:ui-comparison 결제 흐름의 변경 전후 화면을 한 장으로 만들어줘`처럼 요청하세요. Codex에서는 `$ui-comparison`과 함께 이미지 경로, 커밋, PR 중 하나를 주면 됩니다.

에이전트 없이 예시를 재현하려면 복제한 폴더에서 아래 명령을 실행하세요. 화면이 여러 장이면 표시할 순서대로 `--before`와 `--after`를 반복합니다.

```sh
python3 skills/ui-comparison/scripts/compose.py \
  --title 'Notification settings' \
  --before 'Original form' examples/before.png \
  --after 'Updated form' examples/after.png \
  --panel-width 390 \
  --note 'Browser demo, 390 x 570 CSS px at 2x' \
  --output comparison.png
```

## 저장소 구성

```text
skills/ui-comparison/    SKILL.md, capture guidance, and local PNG compositor
.claude-plugin/         Claude Code plugin and marketplace manifests
examples/               Browser demo, source captures, and comparison PNG
tests/                  Compositor checks
```

## 참고한 프로젝트

두 MIT 오픈소스 도구를 같은 예시에서 실행한 뒤 촬영과 화면 확인 절차를 정리했습니다. [출처](ATTRIBUTIONS.md) · [절차를 정한 이유](skills/ui-comparison/references/conflicts.md)

## 라이선스

[MIT](LICENSE)

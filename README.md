# cardputer — Cardputer-Adv 원격 코드/설정 저장소

M5Stack Cardputer-Adv(ESP32-S3)를 위한 코드·설정 보관소입니다.
Pickle이 이 저장소에 파일을 올리고, 기기는 와이파이로 이 저장소의 파일을 받아 갑니다.

> 저장소: `moggo8152-ux/-` (현재 private)
> 기기가 토큰 없이 받아가려면 public 전환이 필요합니다 — `docs/update-flow.md` 참고.

## 구조

    README.md              이 문서
    .gitignore             빌드 산출물·비밀값 제외
    config.example.json    기기 설정 예시 (복사해서 config.json 으로 씀, 커밋 금지)
    apps/hello/main.py     MicroPython 예제 — 와이파이 연결 후 원격 설정을 받아 화면에 표시
    docs/update-flow.md    기기가 저장소에서 파일을 받아가는 두 가지 방식

## 업데이트 흐름 (요약)

1. Pickle이 이 저장소의 파일을 고쳐 커밋·푸시
2. Cardputer가 부팅(또는 타이머) 시 `raw.githubusercontent.com` 의 파일을 받아 적용
3. `.bin` 펌웨어는 Releases 에 올려 두고 Launcher의 Favorite(직접 링크)로 설치

자세한 내용은 `docs/update-flow.md`.

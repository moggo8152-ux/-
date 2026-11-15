# Cardputer-Adv 원격 업데이트 흐름

## 방식 A — 설정/코드 파일 (MicroPython)

기기가 `raw.githubusercontent.com` 의 파일을 직접 받아 적용합니다.

    기기 부팅
      → 와이파이 연결
      → manifest.json 받기 (버전 번호 + 파일 목록)
      → 버전이 다르면 파일별로 받아 /flash 또는 SD에 저장 (/update/ 폴더)
      → 재시작하며 새 설정 적용

- 장점: 케이블 없이, Pickle이 저장소에 올리기만 하면 반영
- 조건: **저장소가 public** 이어야 토큰 없이 받을 수 있음
  (private 저장소는 기기에 fine-grained PAT를 넣어야 하고, 그 토큰이 기기·SD에 남습니다)
- 비밀값(와이파이 비밀번호, 토큰)은 저장소에 올리지 않습니다. `config.json` 은 기기에서 직접 넣습니다.

## 방식 B — 펌웨어(.bin) 배포

1. `.bin` 을 GitHub Releases 에 자산으로 올림
2. 기기의 Launcher → Favorites → 직접 링크 추가
   (예: `https://github.com/moggo8152-ux/-/releases/download/v0.1.0/app.bin`)
3. 기기에서 다운로드·설치. `OTA > Check for Updates` 로 새 버전 확인

## 저장소 공개 범위 선택

| 목적 | 권장 |
|---|---|
| 기기가 토큰 없이 받아가야 함 | public 저장소 (비밀값 없이) |
| 작업 중인 코드·메모 | private 저장소 |
| 둘 다 필요 | private 작업 저장소 + public 배포 저장소 2개 |

현재 연결은 "All repositories" 로 승인되어 있어, 새로 만든 저장소도 자동으로 Pickle에 보입니다.

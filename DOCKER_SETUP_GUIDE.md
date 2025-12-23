# Docker Desktop 설치 및 실행 가이드 (Windows)

## 🔴 현재 문제

**에러 메시지:**
```
error during connect: Get "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/v1.51/containers/json": 
open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

**원인:** Docker Desktop이 설치되지 않았거나 실행되지 않음

---

## ✅ 해결 방법

### 방법 1: Docker Desktop 설치 (미설치인 경우)

#### 1단계: Docker Desktop 다운로드
1. 공식 웹사이트 방문: https://www.docker.com/products/docker-desktop/
2. "Download for Windows" 클릭
3. 설치 파일 다운로드 (약 500MB)

#### 2단계: Docker Desktop 설치
1. 다운로드한 `Docker Desktop Installer.exe` 실행
2. 설치 옵션:
   - ✅ "Use WSL 2 instead of Hyper-V" (권장)
   - ✅ "Add shortcut to desktop"
3. 설치 완료 후 **재시작 필요** (필수!)

#### 3단계: WSL 2 설정 (필요한 경우)
Docker Desktop이 WSL 2를 사용하려면:
```powershell
# PowerShell을 관리자 권한으로 실행
wsl --install
```

재시작 후:
```powershell
wsl --set-default-version 2
```

---

### 방법 2: Docker Desktop 실행 (설치되어 있는 경우)

#### 1단계: Docker Desktop 시작
1. Windows 시작 메뉴에서 "Docker Desktop" 검색
2. "Docker Desktop" 실행
3. 또는 바탕화면 바로가기 더블클릭

#### 2단계: 시작 대기
- Docker Desktop이 완전히 시작될 때까지 대기 (1-3분)
- 시스템 트레이(시계 옆)에 고래 아이콘 🐳 표시 확인
- 아이콘이 초록색이면 정상 작동 중

#### 3단계: 상태 확인
```bash
docker ps
```
- 정상이면 빈 목록이 표시됨 (에러 없음)
- 에러가 나면 아직 시작 중이거나 설정 문제

---

## 🔍 Docker Desktop 설치 여부 확인

### 방법 1: 프로그램 목록 확인
1. Windows 설정 → 앱 → 앱 및 기능
2. "Docker Desktop" 검색
3. 있으면 설치됨, 없으면 미설치

### 방법 2: 파일 시스템 확인
```powershell
# PowerShell에서 실행
Test-Path "C:\Program Files\Docker\Docker\Docker Desktop.exe"
```
- `True`: 설치됨
- `False`: 미설치

---

## 🚀 빠른 해결 체크리스트

- [ ] Docker Desktop 설치 확인
- [ ] Docker Desktop 실행
- [ ] 시스템 트레이에 고래 아이콘 확인
- [ ] `docker ps` 명령어 테스트
- [ ] 에러 없으면 정상!

---

## ⚠️ 자주 발생하는 문제

### 문제 1: "WSL 2 installation is incomplete"
**해결:**
```powershell
# PowerShell을 관리자 권한으로 실행
wsl --install
# 재시작 후
wsl --set-default-version 2
```

### 문제 2: "Hardware assisted virtualization and data execution protection must be enabled"
**해결:**
1. BIOS/UEFI 설정에서 가상화(Virtualization) 활성화
2. Windows 기능에서 "Hyper-V" 활성화

### 문제 3: "Docker Desktop이 시작되지 않음"
**해결:**
1. 작업 관리자에서 "Docker Desktop" 프로세스 종료
2. 다시 실행
3. 그래도 안 되면 재설치

---

## 📝 설치 후 테스트

### 1. Docker 버전 확인
```bash
docker --version
```

### 2. Docker 실행 확인
```bash
docker ps
```

### 3. 간단한 컨테이너 테스트
```bash
docker run hello-world
```

모두 정상이면 설치 완료! ✅

---

## 🎯 다음 단계

Docker Desktop이 정상 작동하면:

```bash
# 1. 이미지 빌드
docker-compose build

# 2. 컨테이너 실행
docker-compose up -d

# 3. 로그 확인
docker-compose logs -f
```

---

## 💡 팁

- Docker Desktop은 시스템 시작 시 자동 실행 설정 가능
- 시스템 트레이 아이콘에서 설정 가능
- 메모리 사용량이 많으므로 필요할 때만 실행해도 됨


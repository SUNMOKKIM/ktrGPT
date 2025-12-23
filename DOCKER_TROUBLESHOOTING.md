# Docker 빌드 에러 해결 가이드

## 🔴 주요 에러 및 해결 방법

### 1. "Docker Desktop이 실행되지 않음" 에러

**에러 메시지:**
```
error during connect: Head "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/_ping": 
open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

**해결 방법:**
1. **Docker Desktop 실행**
   - Windows 시작 메뉴에서 "Docker Desktop" 실행
   - 시스템 트레이에서 Docker 아이콘 확인 (고래 모양)
   - Docker Desktop이 완전히 시작될 때까지 대기 (보통 1-2분)

2. **Docker Desktop 상태 확인**
   ```bash
   docker ps
   ```
   - 정상이면 컨테이너 목록이 표시됨
   - 에러가 나면 Docker Desktop이 아직 시작 중이거나 설치되지 않음

---

### 2. "version 필드 obsolete" 경고

**에러 메시지:**
```
the attribute `version` is obsolete, it will be ignored
```

**해결 방법:**
- ✅ 이미 수정 완료 (`docker-compose.yml`에서 `version` 필드 제거)

---

### 3. "pip install" 실패 에러

**에러 메시지:**
```
ERROR: Could not find a version that satisfies the requirement...
```

**해결 방법:**
1. **requirements.txt 확인**
   - 모든 패키지가 올바른 버전인지 확인

2. **캐시 없이 재빌드**
   ```bash
   docker-compose build --no-cache
   ```

3. **개별 패키지 설치 테스트**
   ```bash
   docker run -it --rm python:3.10-slim pip install torch
   ```

---

### 4. "메모리 부족" 에러

**에러 메시지:**
```
ERROR: failed to solve: process "/bin/sh -c pip install..." did not complete successfully
```

**해결 방법:**
1. **Docker Desktop 메모리 설정**
   - Docker Desktop → Settings → Resources
   - Memory: 최소 4GB 이상 권장

2. **빌드 시 메모리 제한 해제**
   ```bash
   docker-compose build --no-cache --progress=plain
   ```

---

### 5. "포트 이미 사용 중" 에러

**에러 메시지:**
```
Error: bind: address already in use
```

**해결 방법:**
1. **포트 확인**
   ```bash
   netstat -ano | findstr :8000
   ```

2. **다른 포트 사용**
   - `docker-compose.yml`에서 포트 변경:
   ```yaml
   ports:
     - "8001:8000"  # 호스트:컨테이너
   ```

---

## 🚀 빌드 순서

### 1단계: Docker Desktop 실행 확인
```bash
docker ps
```

### 2단계: 이미지 빌드
```bash
docker-compose build
```

### 3단계: 빌드 에러 발생 시
```bash
# 캐시 없이 재빌드
docker-compose build --no-cache

# 상세 로그 확인
docker-compose build --progress=plain
```

### 4단계: 컨테이너 실행
```bash
docker-compose up -d
```

---

## 📋 체크리스트

빌드 전 확인사항:
- [ ] Docker Desktop 실행 중
- [ ] `docker ps` 명령어 정상 작동
- [ ] `requirements.txt` 파일 존재
- [ ] `Dockerfile` 파일 존재
- [ ] `docker-compose.yml` 파일 존재
- [ ] 충분한 디스크 공간 (최소 5GB)
- [ ] 충분한 메모리 (최소 4GB)

---

## 💡 빠른 해결 방법

**가장 흔한 문제: Docker Desktop 미실행**

1. Docker Desktop 실행
2. 완전히 시작될 때까지 대기 (시스템 트레이 아이콘 확인)
3. 다시 빌드 시도:
   ```bash
   docker-compose build
   ```

---

## 🆘 여전히 문제가 있나요?

빌드 로그 전체를 확인:
```bash
docker-compose build --progress=plain 2>&1 | tee build.log
```

그리고 `build.log` 파일의 에러 메시지를 확인하세요.


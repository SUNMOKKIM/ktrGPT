# Docker 빌드 "failed to solve" 에러 해결

## 🔴 에러 원인

**"failed to solve"** 에러는 보통 다음과 같은 경우에 발생합니다:

1. **의존성 충돌**: 패키지 버전이 서로 호환되지 않음
2. **메모리 부족**: torch 같은 큰 패키지 설치 시 메모리 부족
3. **네트워크 문제**: 패키지 다운로드 실패
4. **플랫폼 문제**: ARM/AMD64 호환성 문제

---

## ✅ 해결 방법

### 방법 1: 개선된 Dockerfile 사용 (권장)

이미 Dockerfile을 개선했습니다:
- torch를 CPU 버전으로 설치 (더 작고 빠름)
- 패키지를 단계별로 설치하여 문제 지점 파악 용이
- 기본 패키지 먼저 설치 후 큰 패키지 설치

**빌드:**
```bash
docker-compose build
```

---

### 방법 2: 캐시 없이 재빌드

```bash
docker-compose build --no-cache
```

---

### 방법 3: 단계별 빌드 (문제 지점 파악)

```bash
# 상세 로그 보기
docker-compose build --progress=plain 2>&1 | tee build.log
```

에러가 발생한 단계를 확인하고 해당 패키지만 수정

---

### 방법 4: torch 없이 빌드 (임시)

만약 torch 설치가 계속 실패하면:

**Dockerfile 수정:**
```dockerfile
# torch 설치 부분 주석 처리
# RUN pip install --no-cache-dir torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

**참고:** 이 경우 임베딩 모델이 제대로 작동하지 않을 수 있습니다.

---

### 방법 5: 메모리 증가

Docker Desktop 설정:
1. Docker Desktop → Settings → Resources
2. Memory: 최소 4GB → 8GB로 증가
3. Apply & Restart

---

## 🔍 일반적인 문제 패키지

### torch
- **문제**: 매우 큰 패키지 (수 GB)
- **해결**: CPU 버전 사용 (이미 적용됨)

### transformers
- **문제**: 많은 의존성 필요
- **해결**: 단계별 설치 (이미 적용됨)

---

## 📋 빌드 체크리스트

빌드 전 확인:
- [ ] Docker Desktop 실행 중
- [ ] 충분한 디스크 공간 (최소 10GB)
- [ ] 충분한 메모리 (최소 4GB, 권장 8GB)
- [ ] 인터넷 연결 정상
- [ ] Dockerfile 최신 버전 사용

---

## 🚀 권장 빌드 명령어

```bash
# 1. 캐시 정리 (선택사항)
docker system prune -a

# 2. 빌드 (상세 로그)
docker-compose build --progress=plain

# 3. 에러 발생 시 로그 확인
docker-compose build 2>&1 | tee build.log
```

---

## 💡 팁

1. **첫 빌드는 시간이 오래 걸립니다** (10-30분)
   - torch 다운로드만 수 GB
   - 정상적인 현상입니다

2. **네트워크가 불안정하면 재시도**
   ```bash
   docker-compose build
   ```

3. **특정 패키지만 문제면 requirements.txt에서 제외 후 수동 설치**

---

## 🆘 여전히 문제가 있나요?

에러 로그 전체를 확인:
```bash
docker-compose build --progress=plain 2>&1 | tee build_error.log
```

`build_error.log` 파일의 마지막 부분을 확인하여 정확한 에러 메시지를 찾으세요.


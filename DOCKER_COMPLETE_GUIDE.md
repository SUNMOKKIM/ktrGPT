# 🐳 KTR 챗봇 Docker 배포 완전 가이드

> 이 문서는 Docker를 사용하여 KTR 챗봇을 서버에 배포하는 **전체 과정**을 단계별로 자세히 설명합니다.

---

## 📋 목차

1. [전체 프로세스 개요](#1-전체-프로세스-개요)
2. [서버 환경 설정](#2-서버-환경-설정)
3. [프로젝트 코드 전송](#3-프로젝트-코드-전송)
4. [Docker 설치](#4-docker-설치)
5. [Docker 이미지 빌드](#5-docker-이미지-빌드)
6. [컨테이너 실행](#6-컨테이너-실행)
7. [접속 및 테스트](#7-접속-및-테스트)
8. [문제 해결](#8-문제-해결)

---

## 1. 전체 프로세스 개요

### 배포 아키텍처

```
┌─────────────────────────────────────────────────────────────┐
│                    Docker 배포 프로세스                       │
└─────────────────────────────────────────────────────────────┘

[로컬 Windows PC]
    │
    ├─ 1. 프로젝트 폴더 준비
    │   └─ ktrGPT/ (Python, HTML, 데이터 파일 등)
    │
    ├─ 2. SSH로 서버에 전송
    │   └─ scp -P 5022 -r . ktr@192.168.1.210:~/ktrGPT
    │
    └─ 3. 서버에서 실행
        │
        ├─ a. Docker 설치
        │   └─ dnf install docker-ce docker-ce-cli containerd.io
        │
        ├─ b. Docker 이미지 빌드
        │   └─ docker build -t ktr-chatbot:latest .
        │   └─ [이 과정에서 requirements.txt의 패키지 다운로드]
        │
        ├─ c. 컨테이너 실행
        │   └─ docker run ... ktr-chatbot:latest
        │   └─ [Flask 서버 시작, 포트 8000에서 대기]
        │
        └─ d. 웹 접속
            └─ http://192.168.1.210:8000

결과: 컨테이너 내부에서 Python Flask 앱이 실행됨
```

### 핵심 개념

1. **Docker 이미지 (Image)**
   - 프로그램 + 의존성 패키지 + 실행 환경을 담은 "틀"
   - 예: `ktr-chatbot:latest` (이미지 이름)

2. **Docker 컨테이너 (Container)**
   - 이미지를 실행한 "실제 인스턴스"
   - 독립적인 환경에서 애플리케이션 실행

3. **Docker Compose**
   - 컨테이너 설정(YAML 파일)으로 쉽게 관리

---

## 2. 서버 환경 설정

### 서버 정보

```bash
IP 주소:        192.168.1.210
SSH 포트:       5022 (일반 22 포트가 아님!)
계정 정보:      ktr / ktr!234
서비스 포트:    TCP 8000~9000
OS:             CentOS/RHEL (dnf 패키지 매니저 사용)
```

### 초기 접속

```bash
# Windows PowerShell 또는 Command Prompt
ssh -p 5022 ktr@192.168.1.210

# 비밀번호 입력: ktr!234

# 접속 확인
[ktr@server ~]$ whoami
ktr

[ktr@server ~]$ pwd
/home/ktr
```

---

## 3. 프로젝트 코드 전송

### 3-1. 로컬에서 준비

**현재 위치:**
```
C:\Users\user\Desktop\Work\ktrGPT\
```

**전송할 파일 목록:**
```
ktrGPT/
├── web_chatbot.py          # Flask 서버 메인
├── rag_chatbot_v2.py       # RAG 챗봇 로직
├── question_logger.py      # 로깅 시스템
├── config.py              # 설정 파일
├── requirements.txt        # Python 패키지 목록
├── Dockerfile             # Docker 빌드 정의
├── docker-compose.yml      # 컨테이너 실행 설정
├── .dockerignore          # 제외 파일 목록
├── deploy-server.sh        # 자동 배포 스크립트
├── data/
│   └── data.xlsx          # 질문-답변 데이터
├── templates/
│   ├── index.html         # 웹 UI
│   └── logs.html          # 로그 페이지
└── static/                 # 정적 파일
```

### 3-2. 파일 전송 (방법 1: SCP)

**Windows PowerShell:**
```powershell
# 프로젝트 폴더로 이동
cd C:\Users\user\Desktop\Work\ktrGPT

# 전체 폴더 전송 (재귀적)
scp -P 5022 -r . ktr@192.168.1.210:~/ktrGPT

# 비밀번호 입력: ktr!234
```

**전송 과정:**
```
로그인 ktr@192.168.1.210
web_chatbot.py    100%   12KB    5.2MB/s   00:00
rag_chatbot_v2.py 100%   18KB    5.5MB/s   00:00
requirements.txt  100%    256B   3.1MB/s   00:00
data/data.xlsx    100%   25KB    4.8MB/s   00:00
...
```

### 3-3. 파일 전송 (방법 2: SFTP 클라이언트)

**WinSCP 사용:**
```
1. WinSCP 실행
2. 새 세션:
   - 호스트: 192.168.1.210
   - 포트: 5022
   - 사용자명: ktr
   - 비밀번호: ktr!234
3. 드래그 앤 드롭으로 전체 폴더 업로드
   Windows: C:\Users\user\Desktop\Work\ktrGPT
   Server:  /home/ktr/ktrGPT
```

### 3-4. 전송 확인

**서버에서 확인:**
```bash
# 서버 접속
ssh -p 5022 ktr@192.168.1.210

# 프로젝트 폴더 확인
cd ~/ktrGPT
ls -la

# 결과:
# -rw-r--r-- 1 ktr ktr  12000 Jan 30 10:00 web_chatbot.py
# -rw-r--r-- 1 ktr ktr   18000 Jan 30 10:00 rag_chatbot_v2.py
# -rw-r--r-- 1 ktr ktr   25000 Jan 30 10:00 data/data.xlsx
# ...
```

---

## 4. Docker 설치

### 4-1. 현재 상태 확인

**서버에서:**
```bash
# Docker 설치 여부 확인
docker --version

# 결과: command not found (아직 설치 안 됨)
```

### 4-2. Docker 공식 저장소 추가

```bash
# dnf 플러그인 설치
sudo dnf install -y dnf-plugins-core

# Docker 공식 저장소 추가
sudo dnf config-manager --add-repo \
  https://download.docker.com/linux/centos/docker-ce.repo

# 저장소 확인
dnf repolist | grep docker
```

**실행 결과:**
```
repo id                             repo name
docker-ce-stable/x86_64            Docker CE Stable - x86_64
```

### 4-3. Docker Engine 설치

```bash
# Docker CE (Community Edition) 설치
sudo dnf install docker-ce docker-ce-cli containerd.io docker-compose-plugin -y
```

**설치 과정:**
```
다운로드하는 패키지:
 docker-ce                      xxx MB
 docker-ce-cli                  xxx MB
 containerd.io                  xxx MB
 docker-compose-plugin          xxx MB

총 다운로드 크기: xxx MB
패키지 수: 4개

설치 진행 중...
  docker-ce-xx.x.x-x.el8.x86_64
  docker-ce-cli-xx.x.x-x.el8.x86_64
  containerd.io-xx.x.x-x.el8.x86_64
  docker-compose-plugin-xx.x.x-x.el8.x86_64

완료!
```

### 4-4. Docker 서비스 시작

```bash
# Docker 서비스 시작
sudo systemctl start docker

# 부팅 시 자동 시작 설정
sudo systemctl enable docker

# 서비스 상태 확인
sudo systemctl status docker

# 결과:
# ● docker.service - Docker Application Container Engine
#    Loaded: loaded
#    Active: active (running) since ...
```

### 4-5. 사용자 권한 설정

```bash
# 현재 사용자를 docker 그룹에 추가
sudo usermod -aG docker ktr

# 그룹 확인
groups
# 결과: ktr docker ... (docker 그룹 추가됨)

# 주의: 아직 재로그인 안 했으므로 권한 적용 안 됨!
```

### 4-6. 재로그인 (권한 적용)

```bash
# 현재 세션 종료
exit

# 서버 재접속
ssh -p 5022 ktr@192.168.1.210

# docker 그룹 확인
groups
# 결과: ktr docker wheel ... (docker 그룹 확인됨!)

# Docker 명령어 테스트
docker ps
# 결과: 빈 테이블 (정상 작동!)
```

---

## 5. Docker 이미지 빌드

### 5-1. Dockerfile 확인

**서버에서:**
```bash
cd ~/ktrGPT
cat Dockerfile
```

**Dockerfile 내용:**
```dockerfile
# Python 3.9 베이스 이미지 사용
FROM python:3.9-slim

# 작업 디렉토리 설정
WORKDIR /app

# 시스템 패키지 설치
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# requirements.txt 복사 및 패키지 설치
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 프로젝트 파일 복사
COPY . .

# 로그 디렉토리 생성
RUN mkdir -p logs

# 포트 노출
EXPOSE 8000

# 서버 실행
CMD ["python", "web_chatbot.py"]
```

### 5-2. requirements.txt 내용

```bash
cat requirements.txt
```

**내용:**
```
torch>=2.0.0
transformers>=4.30.0
datasets>=2.12.0
pandas>=1.5.0
openpyxl>=3.1.0
scikit-learn>=1.3.0
numpy>=1.24.0
tqdm>=4.65.0
openai>=1.0.0
accelerate>=0.20.0
evaluate>=0.4.0
flask>=3.0.0
pillow>=10.0.0
sentence-transformers>=2.2.0
```

### 5-3. 이미지 빌드 실행

```bash
# 프로젝트 폴더에서
cd ~/ktrGPT

# Docker 이미지 빌드
docker build -t ktr-chatbot:latest .
```

**빌드 과정 (상세):**

```bash
# Step 1: 베이스 이미지 다운로드
Step 1/10 : FROM python:3.9-slim
 ---> 7d23d62b53f1
# Python 3.9 베이스 이미지 다운로드 (~150MB)

# Step 2: 작업 디렉토리 설정
Step 2/10 : WORKDIR /app
 ---> Running in a1b2c3d4e5f6
Removing intermediate container a1b2c3d4e5f6
 ---> 8e9f0a1b2c3d

# Step 3: 시스템 패키지 설치
Step 3/10 : RUN apt-get update && apt-get install -y ...
 ---> Running in b2c3d4e5f6a7
# gcc, g++ 컴파일러 설치 (패키지 빌드용)

# Step 4: requirements.txt 복사
Step 4/10 : COPY requirements.txt .
 ---> 9f0a1b2c3d4e
# requirements.txt를 컨테이너 /app/ 경로로 복사

# Step 5: Python 패키지 설치 (가장 오래 걸림!)
Step 5/10 : RUN pip install --no-cache-dir -r requirements.txt
 ---> Running in c3d4e5f6a7b8

# 각 패키지 다운로드 및 설치
Collecting torch>=2.0.0
  Downloading torch-2.1.0-cp39-cp39-linux_x86_64.whl (774.2 MB)
Installing collected packages: ...
  Successfully installed ...
# torch: PyTorch 딥러닝 라이브러리 (~700MB)
# transformers: Hugging Face 모델 라이브러리 (~100MB)
# pandas: 데이터 처리 (~30MB)
# ... (총 ~2GB)

# Step 6: 프로젝트 파일 복사
Step 6/10 : COPY . .
 ---> a1b2c3d4e5f6
# 모든 프로젝트 파일 복사

# Step 7: 로그 디렉토리 생성
Step 7/10 : RUN mkdir -p logs
 ---> b2c3d4e5f6a7

# Step 8: 포트 노출
Step 8/10 : EXPOSE 8000
 ---> c3d4e5f6a7b8

# Step 9: 실행 명령 설정
Step 9/10 : CMD ["python", "web_chatbot.py"]
 ---> d4e5f6a7b8c9

# 완료
Successfully built abc123def456
Successfully tagged ktr-chatbot:latest
```

**빌드 시간:**
- 베이스 이미지 다운로드: 1-2분
- 패키지 설치: 5-10분 (인터넷 속도에 따라)
- 전체: **10-15분**

### 5-4. 이미지 확인

```bash
# 생성된 이미지 확인
docker images ktr-chatbot

# 결과:
# REPOSITORY      TAG       IMAGE ID       CREATED         SIZE
# ktr-chatbot     latest    abc123def456   2 minutes ago   2.5GB

# 전체 이미지 목록
docker images

# 결과:
# python          3.9-slim  xyz789        ...            150MB
# ktr-chatbot     latest    abc123def456  ...            2.5GB
```

**이미지 크기 분석:**
```
기본 Python:      150 MB
패키지 설치:      +2.35 GB
총합:            2.5 GB
```

---

## 6. 컨테이너 실행

### 6-1. Docker Compose 파일 확인

```bash
cat docker-compose.yml
```

**내용:**
```yaml
version: '3.8'

services:
  ktr-chatbot:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: ktr-chatbot
    ports:
      - "8000:8000"  # 호스트:컨테이너 포트 매핑
    volumes:
      # 데이터 파일 마운트
      - ./data:/app/data
      # 로그 파일 마운트
      - ./logs:/app/logs
    environment:
      - FLASK_ENV=production
      - PYTHONUNBUFFERED=1
    restart: unless-stopped
    networks:
      - ktr-network

networks:
  ktr-network:
    driver: bridge
```

### 6-2. 컨테이너 실행

```bash
# docker run으로 직접 실행 (docker-compose 없이)
docker run -d \
  --name ktr-chatbot \
  -p 8000:8000 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  --restart unless-stopped \
  ktr-chatbot:latest

# Docker Compose가 설치되어 있다면
docker compose up -d
```

**실행 과정:**

```bash
# docker run으로 실행 (docker-compose 없이)
[ktr@server ktrGPT]$ docker run -d \
>   --name ktr-chatbot \
>   -p 8000:8000 \
>   -v $(pwd)/data:/app/data \
>   -v $(pwd)/logs:/app/logs \
>   --restart unless-stopped \
>   ktr-chatbot:latest

# 결과
a1b2c3d4e5f6789   # 컨테이너 ID

# 컨테이너가 백그라운드로 실행됨
```

### 6-3. 실행 상태 확인

```bash
# 실행 중인 컨테이너 확인
docker ps

# 결과:
# CONTAINER ID   IMAGE              STATUS         PORTS
# a1b2c3d4e5f6   ktr-chatbot:latest Up 2 minutes   0.0.0.0:8000->8000/tcp
```

**상태 설명:**
- **CONTAINER ID**: 컨테이너 고유 ID
- **IMAGE**: 사용한 이미지
- **STATUS**: Up 2 minutes (2분 전부터 실행 중)
- **PORTS**: 8000:8000 (호스트의 8000번 포트 → 컨테이너 8000번 포트)

### 6-4. 로그 확인

```bash
# 실시간 로그 확인
docker logs -f ktr-chatbot

# 결과:
# ============================================================
# Chat KTR 서버 시작
# ============================================================
# URL: http://localhost:8000
# 지식 베이스: 27개 질문-답변
# 의미 기반 검색 활성화
# ============================================================
#
# * Running on http://0.0.0.0:8000
# WARNING: This is a development server.
```

**로그 분석:**
1. 챗봇 초기화 완료
2. 27개 질문-답변 데이터 로드
3. Flask 서버가 8000번 포트에서 실행 중

---

## 7. 접속 및 테스트

### 7-1. 브라우저 접속

**접속 URL:**
```
http://192.168.1.210:8000
```

### 7-2. 기능 테스트

**1. 메인 페이지 확인**
- KTR 로고 표시
- 추천 질문 4개 버튼
- 채팅 입력창

**2. 질문 테스트**
- "그룹웨어 주소가 뭐야?" 입력
- Enter 또는 전송 버튼 클릭
- 답변 확인

**3. 로그 페이지 확인**
```
http://192.168.1.210:8000/logs
```

---

## 8. 문제 해결

### 8-1. 권한 문제

**오류:**
```
permission denied while trying to connect to the Docker daemon socket
```

**해결:**
```bash
# 재로그인
exit
ssh -p 5022 ktr@192.168.1.210

# 확인
docker ps
```

### 8-2. 포트 이미 사용 중

**오류:**
```
port is already allocated
```

**해결:**
```bash
# 포트 사용 프로세스 확인
sudo netstat -tulpn | grep 8000

# 프로세스 종료
sudo kill -9 <PID>

# 컨테이너 재시작
docker restart ktr-chatbot
```

### 8-3. 컨테이너 실행 실패

**로그 확인:**
```bash
# 최근 로그 확인
docker logs ktr-chatbot

# 전체 로그 확인
docker logs ktr-chatbot > /tmp/chatbot.log
cat /tmp/chatbot.log
```

### 8-4. 이미지 재빌드

```bash
# 기존 컨테이너 중지 및 삭제
docker stop ktr-chatbot
docker rm ktr-chatbot

# 이미지 삭제 (선택)
docker rmi ktr-chatbot:latest

# 재빌드
docker build -t ktr-chatbot:latest .

# 컨테이너 재실행
docker run -d \
  --name ktr-chatbot \
  -p 8000:8000 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  --restart unless-stopped \
  ktr-chatbot:latest
```

### 8-5. docker-compose 명령어 없음

**오류:**
```
docker-compose: command not found
```

**해결:**
- `docker-compose`가 설치되어 있지 않아도 `docker run`으로 실행 가능
- 위의 docker run 명령어 사용

---

## 📊 전체 프로세스 타임라인

```
시간     단계                     실행 명령
──────────────────────────────────────────────────
00:00 ─ 프로젝트 준비             (로컬)
01:00 ─ 파일 전송                 scp -P 5022 ...
02:00 ─ Docker 설치               sudo dnf install ...
03:00 ─ 재로그인                   ssh -p 5022 ...
04:00 ─ 이미지 빌드 시작           docker build ...
       ↓ (패키지 다운로드)
14:00 ─ 이미지 빌드 완료           Successfully built
14:30 ─ 컨테이너 실행              docker compose up -d
15:00 ─ 접속 테스트                http://192.168.1.210:8000
```

---

## 🎯 핵심 요약

### Docker 배포의 장점

1. **환경 일관성**
   - 개발/테스트/운영 환경 동일
   - "내 컴퓨터에서는 되는데" 문제 해결

2. **의존성 관리**
   - 모든 패키지를 이미지에 포함
   - 간단한 배포

3. **격리**
   - 다른 서비스와 충돌 없음
   - 쉽게 삭제/재생성 가능

4. **확장성**
   - 여러 서버에 동일하게 배포
   - 로드 밸런싱 용이

### 배포 경로 요약

```
[Windows PC]
  ├─ Python 코드 작성
  ├─ requirements.txt 작성
  ├─ Dockerfile 작성
  └─ 파일 전송
         ↓
  [Linux Server]
  ├─ 코드 수신
  ├─ Docker 설치
  ├─ 이미지 빌드
  │   └─ Python 패키지 설치
  ├─ 컨테이너 실행
  │   └─ Flask 서버 시작
  └─ 웹 접속 가능!
```

---

## ✅ 완료 체크리스트

- [x] 서버 SSH 접속 가능
- [x] 프로젝트 파일 전송 완료
- [x] Docker 설치 완료
- [x] Docker 권한 설정 완료
- [x] 이미지 빌드 완료
- [x] 컨테이너 실행 중
- [x] 웹 접속 가능
- [x] 챗봇 기능 정상 작동

---

## 📝 데이터 업데이트 방법

### 엑셀 파일 변경 후 서버 업데이트

**간단한 방법 (컨테이너 재시작):**

```bash
# 1. 로컬에서 수정된 data.xlsx 전송
scp -P 5022 data/data.xlsx ktr@192.168.1.210:~/ktrGPT/data/

# 2. 서버에서 컨테이너 재시작
ssh -p 5022 ktr@192.168.1.210
docker restart ktr-chatbot

# 3. 로그 확인
docker logs ktr-chatbot
```

**완전 재배포 (코드도 변경됨):**

```bash
# 1. 로컬에서 전체 파일 전송
scp -P 5022 -r . ktr@192.168.1.210:~/ktrGPT/

# 2. 서버에서 접속
ssh -p 5022 ktr@192.168.1.210

# 3. 기존 컨테이너 중지 및 삭제
cd ~/ktrGPT
docker stop ktr-chatbot
docker rm ktr-chatbot

# 4. 이미지 재빌드 (선택)
docker build -t ktr-chatbot:latest .

# 5. 컨테이너 재실행
docker run -d \
  --name ktr-chatbot \
  -p 8000:8000 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  --restart unless-stopped \
  ktr-chatbot:latest
```

---

## 📞 추가 정보

- 상세 문서: `DOCKER_INSTALL.md`
- 빠른 시작: `QUICK_START_DOCKER.md`
- 문제 해결: `troubleshoot_docker.md`
- 데이터 업데이트: 위의 "데이터 업데이트 방법" 참고

---

**이제 Docker를 통한 KTR 챗봇 배포가 완료되었습니다!** 🎉


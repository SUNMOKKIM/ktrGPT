# KTR 지식 챗봇

KTR(한국화학융합시험연구원) 직원을 위한 AI 챗봇 시스템입니다.

## 🚀 빠른 시작

### 로컬에서 실행

```bash
# 가상환경 활성화
python -m venv venv
venv\Scripts\activate

# 패키지 설치
pip install -r requirements.txt

# 서버 실행
python web_chatbot.py
```

접속: `http://localhost:8000`

### Docker로 배포 (서버가 깨끗한 상태에서 처음 배포)

#### 1단계: 서버에 파일 전송

```bash
# 로컬에서 프로젝트 전체를 서버로 전송
scp -P <PORT> -r . ktr@<SERVER_IP>:~/ktrGPT
```

#### 2단계: 서버 접속 및 Docker 설치

```bash
# 서버에 SSH 접속
ssh -p <PORT> ktr@<SERVER_IP>

# 프로젝트 폴더로 이동
cd ~/ktrGPT

# Docker 설치 (미설치인 경우)
# Ubuntu/Debian:
sudo apt-get update
sudo apt-get install -y docker.io docker-compose
sudo systemctl start docker
sudo systemctl enable docker

# Docker 이미지 빌드
docker-compose build

# 컨테이너 실행
docker-compose up -d

# 로그 확인
docker-compose logs -f
```

#### 3단계: 접속 확인

```bash
# 배포 완료 후 출력되는 주소로 접속
# 예: http://192.168.1.210:8000
```

접속: `http://<SERVER_IP>:8000`

#### 주의사항
- 서버에 Docker가 설치되어 있지 않아도 괜찮습니다. 스크립트가 자동으로 설치합니다.
- 처음 배포 시 Docker 설치로 인해 5-10분 정도 소요될 수 있습니다.
- Docker 그룹 권한 문제 시 스크립트 안내에 따라 재접속 후 다시 실행하세요.

## 🔧 서버 필요사항

### 최소 요구사항
- **OS**: Linux (CentOS/RHEL 권장)
- **SSH**: 접속 가능한 SSH 서버
- **권한**: Docker 설치 권한 (sudo)
- **네트워크**: 인터넷 연결 (Docker 이미지 다운로드용)
- **포트**: 8000번 포트 열려 있어야 함

### 설치되는 것들
- Docker Engine
- Python 3.9 (Docker 이미지 내부)
- Flask 웹 서버
- 한국어 임베딩 모델 (jhgan/ko-sroberta-multitask)

### 데이터 저장
- `/home/ktr/ktrGPT/data/` - 엑셀 데이터 파일
- `/home/ktr/ktrGPT/logs/` - 미답변 질문 로그

## 📚 문서

### 배포 가이드
- **`DOCKER_COMPLETE_GUIDE.md`** - Docker 배포 완전 가이드
- **`UPDATE_AND_REDEPLOY.md`** - 엑셀 데이터 업데이트 방법

### 문제 해결
- **`DOCKER_LOG_EXPLAIN.md`** - Docker 로그 해석
- **`troubleshoot_docker.md`** - Docker 문제 해결

## 🎯 주요 기능

- ✅ 의미 기반 검색 - 비슷한 질문도 찾아서 답변
- ✅ Excel 데이터 기반 - 기존 교육 자료 활용
- ✅ 웹 인터페이스 - 사용하기 쉬운 UI
- ✅ 미답변 질문 자동 로깅 - 관리자가 확인 가능
- ✅ 질문 개수 자동 표시 - 엑셀 데이터에 맞게 업데이트

## 🏗️ 프로젝트 구조

```
ktrGPT/
├── web_chatbot.py          # Flask 서버 메인
├── rag_chatbot_v2.py       # RAG 챗봇 로직
├── question_logger.py      # 로깅 시스템
├── config.py               # 설정 파일
├── requirements.txt        # Python 패키지
├── Dockerfile              # Docker 이미지 정의
├── docker-compose.yml      # Docker Compose 설정
├── data/
│   └── data.xlsx           # 질문-답변 데이터
├── templates/
│   ├── index.html          # 웹 UI
│   └── logs.html           # 로그 페이지
└── logs/                   # 로그 파일
```

## 📝 사용 가이드

### 데이터 업데이트 (간단 2단계)

```bash
# 1. 파일 전송
scp -P <PORT> data/data.xlsx ktr@<SERVER_IP>:~/ktrGPT/data/

# 2. 컨테이너 재시작
ssh -p <PORT> ktr@<SERVER_IP> "docker restart ktr-chatbot"
```

**끝!** 새 데이터가 자동으로 로드됩니다.

### 로그 확인
```bash
# 서버 접속 후
ssh -p <PORT> ktr@<SERVER_IP>
docker logs ktr-chatbot
```

## 🤝 기여

버그 리포트나 기능 제안은 Issues를 통해 알려주세요.

## 📄 라이선스

MIT License
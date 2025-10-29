# 📋 KTR 챗봇 프로젝트 현황

## ✅ 프로젝트 정리 완료

### 🗂️ 최종 파일 구조

```
ktrGPT/
├── 📄 핵심 파일
│   ├── web_chatbot.py              # Flask 서버 메인
│   ├── rag_chatbot_v2.py           # RAG 챗봇 로직
│   ├── question_logger.py          # 로깅 시스템
│   ├── config.py                   # 설정 파일
│   └── requirements.txt            # Python 패키지
│
├── 🐳 Docker 파일
│   ├── Dockerfile                  # Docker 이미지 정의
│   ├── docker-compose.yml          # Docker Compose 설정
│   ├── .dockerignore               # 제외 파일
│   └── deploy-server.sh            # 자동 배포 스크립트 ⭐
│
├── 📚 문서
│   ├── README.md                   # 프로젝트 설명 ⭐
│   ├── DOCKER_COMPLETE_GUIDE.md    # Docker 배포 완전 가이드 ⭐
│   ├── SERVER_INFO.md              # 서버 접속 정보
│   ├── UPDATE_AND_REDEPLOY.md      # 데이터 업데이트 방법
│   ├── DOCKER_LOG_EXPLAIN.md       # 로그 해석 가이드
│   └── troubleshoot_docker.md       # 문제 해결
│
├── 📁 데이터
│   ├── data/data.xlsx              # 질문-답변 데이터
│   ├── templates/
│   │   ├── index.html              # 웹 UI (수정됨!)
│   │   └── logs.html               # 로그 페이지
│   └── logs/                       # 로그 파일
│
└── 🗑️ 제거된 파일 (중복/불필요)
    ├── ❌ 구버전 가이드 (COMPLETE_GUIDE, FINAL_SETUP 등)
    ├── ❌ 중복 문서 (여러 README 변형)
    ├── ❌ 사용 안 하는 스크립트
    └── ✅ 정리 완료!
```

---

## 🎯 주요 기능

### ✅ 완료된 기능
1. **의미 기반 검색** - 한국어 특화 임베딩 모델
2. **엑셀 데이터 기반** - 질문-답변 데이터 관리
3. **웹 인터페이스** - 사용자 친화적 UI
4. **자동 로깅** - 미답변 질문 수집
5. **질문 개수 자동 표시** - 엑셀 데이터에 맞게 업데이트
6. **Docker 배포** - 서버 배포 완료

### 📊 현재 상태
- 로컬 서버: ✅ 작동 중 (`http://192.168.201.216:8000`)
- 서버 (Docker): ✅ 작동 중 (`http://192.168.1.210:8000`)
- 질문 개수: 28개
- 웹 UI: 최신 버전 적용 완료

---

## 📖 사용 방법

### 1. 데이터 업데이트
```bash
# 엑셀 수정 후 파일 전송
scp -P 5022 data/data.xlsx ktr@192.168.1.210:~/ktrGPT/data/

# 서버에서 재시작
ssh -p 5022 ktr@192.168.1.210
docker restart ktr-chatbot
```

### 2. 서버 관리
```bash
# 서버 접속
ssh -p 5022 ktr@192.168.1.210

# 로그 확인
docker logs -f ktr-chatbot

# 컨테이너 재시작
docker restart ktr-chatbot

# 접속 주소 확인
hostname -I
```

### 3. 웹 화면 접속
- 서버: `http://192.168.1.210:8000`
- 로컬: `http://192.168.201.216:8000`

---

## 📚 필수 문서

### 시작하기
1. **README.md** - 프로젝트 개요
2. **DOCKER_COMPLETE_GUIDE.md** - Docker 배포 가이드 (꼭 읽기!)

### 배포하기
1. **SERVER_INFO.md** - 서버 정보
2. **deploy-server.sh** - 자동 배포 스크립트

### 데이터 관리
1. **UPDATE_AND_REDEPLOY.md** - 엑셀 업데이트 방법

### 문제 해결
1. **DOCKER_LOG_EXPLAIN.md** - 로그 해석
2. **troubleshoot_docker.md** - Docker 문제

---

## 🎉 최종 정리

### 제거된 파일 (중복/불필요)
- ❌ COMPLETE_GUIDE.md
- ❌ DOCKER_DEPLOY.md
- ❌ DOCKER_INSTALL.md
- ❌ QUICK_START_DOCKER.md
- ❌ README_DOCKER.md
- ❌ FINAL_SETUP.md
- ❌ FINAL_README.md
- ❌ START.md
- ❌ 여러 기타 중복 문서들

### 보존된 파일 (핵심만!)
- ✅ README.md (업데이트됨!)
- ✅ DOCKER_COMPLETE_GUIDE.md (최신!)
- ✅ SERVER_INFO.md
- ✅ UPDATE_AND_REDEPLOY.md
- ✅ deploy-server.sh (수정됨!)

---

## 🚀 다음 단계

1. **정기적 데이터 추가** - 엑셀에 질문 추가하여 챗봇 개선
2. **로그 확인** - 미답변 질문 확인 및 답변 추가
3. **성능 모니터링** - 응답 시간 및 사용자 피드백

---

**프로젝트 정리 완료! 🎉**


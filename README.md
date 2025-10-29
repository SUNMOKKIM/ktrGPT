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

### Docker로 배포

```bash
# 서버에 접속
ssh -p 5022 ktr@192.168.1.210

# 배포 실행
cd ~/ktrGPT
bash deploy-server.sh
```

접속: `http://192.168.1.210:8000`

## 📚 문서

### 배포 가이드
- **`DOCKER_COMPLETE_GUIDE.md`** - Docker 배포 완전 가이드 (꼭 읽어보세요!)
- **`SERVER_INFO.md`** - 서버 접속 정보
- **`QUICK_START_DOCKER.md`** - 빠른 시작 (3단계)

### 데이터 업데이트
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
├── deploy-server.sh        # 자동 배포 스크립트
├── data/
│   └── data.xlsx           # 질문-답변 데이터
├── templates/
│   ├── index.html          # 웹 UI
│   └── logs.html           # 로그 페이지
└── logs/                   # 로그 파일
```

## 🔧 서버 정보

- **IP**: 192.168.1.210 (외부), 192.168.201.216 (내부)
- **SSH 포트**: 5022
- **계정**: ktr / ktr!234
- **접속**: `http://192.168.1.210:8000`

## 📝 사용 가이드

### 데이터 추가
1. `data/data.xlsx` 파일 수정
2. 파일 서버로 전송: `scp -P 5022 data/data.xlsx ktr@192.168.1.210:~/ktrGPT/data/`
3. 컨테이너 재시작: `docker restart ktr-chatbot`

### 로그 확인
```bash
# 서버 접속
ssh -p 5022 ktr@192.168.1.210

# 로그 확인
docker logs ktr-chatbot

# 접속 주소 확인
bash CHECK_ACCESS_URL.sh
```

## 🤝 기여

버그 리포트나 기능 제안은 Issues를 통해 알려주세요.

## 📄 라이선스

MIT License
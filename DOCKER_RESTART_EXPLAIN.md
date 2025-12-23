# 🔍 Docker 컨테이너 재시작 원리

## 🤔 왜 컨테이너만 재시작해도 서버가 바로 띄워질까?

### 1️⃣ Dockerfile의 CMD 명령어

```dockerfile
# Dockerfile 마지막 줄
CMD ["python", "web_chatbot.py"]
```

**이게 핵심입니다!**
- 컨테이너가 **시작될 때마다** 이 명령어가 자동으로 실행됩니다
- `docker restart` 하면 → 컨테이너가 재시작되면서 → `CMD` 명령어가 다시 실행됩니다

### 2️⃣ 동작 순서

```
컨테이너 재시작
    ↓
CMD ["python", "web_chatbot.py"] 실행
    ↓
web_chatbot.py가 Flask 서버 시작
    ↓
새로운 데이터 로드 (data.xlsx)
    ↓
서버가 바로 띄워짐!
```

### 3️⃣ 볼륨 마운트 (데이터는 왜 바로 반영되나?)

```yaml
# docker-compose.yml
volumes:
  - ./data:/app/data    # 서버의 data 폴더 = 컨테이너의 data 폴더
```

**마운트된 폴더는 즉시 반영됩니다:**
- 파일을 교체하면 → 컨테이너 내부에서도 바로 보입니다
- 컨테이너 재시작 → `web_chatbot.py` 실행 → 새 파일 읽음 → 완료!

### 4️⃣ 전체 흐름도

```
1. 데이터 파일 수정 (로컬)
   data/data.xlsx 수정

2. 파일 전송 (서버)
   scp data/data.xlsx ktr@server:~/ktrGPT/data/
   ↓ 파일이 서버로 복사됨

3. 컨테이너 재시작
   docker restart ktr-chatbot
   ↓
   3-1. 컨테이너 프로세스 종료
   3-2. 컨테이너 다시 시작
   3-3. CMD 명령어 실행: "python web_chatbot.py"
   3-4. web_chatbot.py가 시작되면서:
        - Flask 서버 시작
        - data/data.xlsx 파일 읽기 (볼륨 마운트로 연결됨)
        - 28개 질문 임베딩 생성
        - 서버 대기 상태로 전환
   
4. 서버가 바로 띄워짐!
   http://<SERVER_IP>:8000 접속 가능
```

## 🎯 핵심 포인트

### ✅ CMD 명령어가 자동 실행
```bash
# 컨테이너 실행할 때
docker start ktr-chatbot  # → CMD 실행됨
docker restart ktr-chatbot # → CMD 실행됨 (재시작이니까)
```

### ✅ 볼륨 마운트로 데이터 즉시 반영
```yaml
# 서버의 파일을 수정하면
./data/data.xlsx ← 이 파일이 수정되면

# 컨테이너 내부에서도 바로 보임
/app/data/data.xlsx ← 이 파일도 같이 바뀜
```

### ✅ 이미지는 따로 빌드할 필요 없음
- 애플리케이션 코드(`web_chatbot.py`, `rag_chatbot_v2.py` 등)는 **이미지 안에 들어가 있음**
- 데이터만 바뀌면 → 이미지 재빌드 불필요
- 컨테이너 재시작만 하면 → 새 데이터 로드됨

## 🔄 요약

| 단계 | 무슨 일이 일어나는가? |
|------|---------------------|
| **1. 파일 교체** | 서버의 `data/data.xlsx` 파일이 새 파일로 교체됨 |
| **2. 컨테이너 재시작** | `docker restart` 명령어 실행 |
| **3. CMD 실행** | Dockerfile의 `CMD ["python", "web_chatbot.py"]` 자동 실행 |
| **4. 서버 시작** | `web_chatbot.py`가 Flask 서버를 시작하고 새 데이터 로드 |
| **5. 완료** | 서버가 바로 띄워져서 접속 가능! |

## 💡 왜 이렇게 설계했나?

### 장점
- ✅ **빠름**: 이미지 재빌드 불필요 (수분 → 수초)
- ✅ **간편함**: 명령어 한 줄이면 끝
- ✅ **데이터 유지**: 볼륨 마운트로 데이터가 컨테이너 밖에 저장
- ✅ **자동화**: CMD 명령어로 서버가 자동으로 시작

### 핵심은 CMD!

```dockerfile
CMD ["python", "web_chatbot.py"]
```

이 한 줄 때문에 컨테이너가 시작될 때마다 서버가 자동으로 띄워집니다!

---

**결론: 컨테이너 재시작 = CMD 명령어 실행 = web_chatbot.py 실행 = 서버 자동 시작!**


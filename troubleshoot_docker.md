# 🔧 Docker 권한 문제 해결

## ❌ 문제

```
permission denied while trying to connect to the Docker daemon socket
```

## ✅ 해결 방법

### 빠른 해결 (방법 1)

**서버에서 실행:**

```bash
# 1. 로그아웃
exit

# 2. 재접속
ssh -p 5022 ktr@192.168.1.210

# 3. 권한 확인
groups
# docker 그룹이 표시되어야 함

# 4. 배포 재시도
cd ~/ktrGPT
bash deploy-server.sh
```

---

### 수동 해결 (방법 2)

**서버에서 실행:**

```bash
# docker 그룹 확인
groups

# docker 그룹 없으면 추가
sudo usermod -aG docker ktr

# 로그아웃 후 재접속
exit
ssh -p 5022 ktr@192.168.1.210

# 권한 확인
docker ps
# 정상 작동해야 함

# 배포 재시도
cd ~/ktrGPT
bash deploy-server.sh
```

---

### 임시 해결 (방법 3)

**권한 없이 실행 (비추천):**

```bash
# sudo 사용
cd ~/ktrGPT
sudo docker build -t ktr-chatbot:latest .
sudo docker compose up -d

# 로그 확인
sudo docker logs -f ktr-chatbot
```

---

## 📝 권한 문제 원인

- Docker 데몬이 `/var/run/docker.sock` 소켓에만 접근 가능
- 소켓 접근 권한은 `docker` 그룹에만 있음
- 새로운 그룹 멤버십은 **재로그인** 후 적용

## ✅ 확인 방법

```bash
# 권한 확인
docker ps

# 성공 시: 컨테이너 목록 표시
# 실패 시: permission denied 오류
```

---

## 🚀 완료!

권한 문제 해결 후 배포 진행하세요!


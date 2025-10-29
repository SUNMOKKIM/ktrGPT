#!/bin/bash
# KTR 챗봇 서버 배포 스크립트
# 서버에서 실행: bash deploy-server.sh

echo "🚀 KTR 챗봇 서버 배포 시작..."
echo ""

# 1. Docker 설치 확인
echo "🔍 1단계: Docker 설치 확인 중..."
if ! command -v docker &> /dev/null; then
    echo "⚠️  Docker가 설치되지 않음. 공식 Docker 설치 시도..."
    
    # dnf 사용 (CentOS/RHEL 8+)
    if command -v dnf &> /dev/null; then
        echo "📦 Docker 공식 저장소 추가 중..."
        sudo dnf install -y dnf-plugins-core
        sudo dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
        
        echo "📦 Docker Engine 설치 중..."
        sudo dnf install docker-ce docker-ce-cli containerd.io docker-compose-plugin -y
        
        # docker 그룹에 사용자 추가
        sudo usermod -aG docker $USER
        echo "✅ Docker 설치 완료! 재로그인 필요: exit 후 재접속"
        
    elif command -v yum &> /dev/null; then
        echo "📦 Docker 설치 중..."
        sudo yum install docker -y
        
    elif command -v apt-get &> /dev/null; then
        echo "📦 Docker 설치 중..."
        sudo apt-get install docker.io -y
    else
        echo "❌ Docker를 설치할 수 없습니다. 수동으로 설치해주세요."
        exit 1
    fi
fi

# Docker 서비스 시작
sudo systemctl start docker
sudo systemctl enable docker

# docker 그룹 확인 및 추가 (권한 문제 해결)
if ! groups | grep -q docker; then
    echo "⚠️  현재 사용자가 docker 그룹에 없습니다."
    sudo usermod -aG docker $USER
    echo ""
    echo "⚠️  재로그인이 필요합니다. 현재 스크립트를 종료하고:"
    echo "   1. exit 명령으로 로그아웃"
    echo "   2. ssh -p 5022 ktr@192.168.1.210 로 재접속"
    echo "   3. cd ~/ktrGPT && bash deploy-server.sh"
    exit 1
fi

# 2. 프로젝트 폴더로 이동
echo "📁 2단계: 프로젝트 폴더로 이동..."
cd ~/ktrGPT || cd /home/ktr/ktrGPT || {
    echo "❌ ktrGPT 폴더를 찾을 수 없습니다."
    exit 1
}

# 3. Docker 이미지 빌드 또는 로드
echo "📦 3단계: Docker 이미지 준비 중..."

# 이미지가 이미 있는지 확인
if docker images ktr-chatbot:latest | grep -q ktr-chatbot; then
    echo "✅ 이미지가 이미 존재합니다."
elif [ -f ktr-chatbot.tar ]; then
    echo "📥 tar 파일에서 이미지 로드 중..."
    docker load < ktr-chatbot.tar
    if [ $? -ne 0 ]; then
        echo "❌ 이미지 로드 실패!"
        exit 1
    fi
    echo "✅ 이미지 로드 완료!"
else
    echo "🔨 이미지가 없으므로 빌드 시작..."
    docker build -t ktr-chatbot:latest .
    if [ $? -ne 0 ]; then
        echo "❌ 이미지 빌드 실패!"
        exit 1
    fi
    echo "✅ 이미지 빌드 완료!"
fi

# 4. 기존 컨테이너 중지 및 제거
echo "🛑 4단계: 기존 컨테이너 정리 중..."
docker stop ktr-chatbot 2>/dev/null
docker rm ktr-chatbot 2>/dev/null

# 5. 컨테이너 실행
echo "🎬 5단계: 컨테이너 실행 중..."

# docker-compose 사용 시
if [ -f docker-compose.yml ] && command -v docker-compose &> /dev/null; then
    docker-compose up -d
# 또는 docker compose (새 버전)
elif [ -f docker-compose.yml ] && command -v docker &> /dev/null && docker compose version &> /dev/null; then
    docker compose up -d
else
    # docker run 사용 (fallback)
    echo "📦 docker-compose 없음, docker run 사용"
    docker run -d \
      --name ktr-chatbot \
      -p 8000:8000 \
      -v $(pwd)/data:/app/data \
      -v $(pwd)/logs:/app/logs \
      --restart unless-stopped \
      ktr-chatbot:latest
fi

# 6. 실행 확인
echo "✅ 컨테이너 실행 완료!"
echo ""
echo "📊 컨테이너 상태:"
docker ps | grep ktr-chatbot

echo ""
echo "📝 로그 확인:"
echo "   docker logs -f ktr-chatbot"
echo ""
echo "🌐 접속 주소:"
echo "--------------------------------"
for ip in $(hostname -I); do
    echo "   http://${ip}:8000"
done
echo ""
echo "🎉 배포 완료!"

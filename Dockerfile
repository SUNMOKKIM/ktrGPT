# Python 3.10 기반 이미지
FROM python:3.10-slim

# 작업 디렉토리 설정
WORKDIR /app

# 시스템 패키지 업데이트 및 필요한 패키지 설치
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# pip 업그레이드
RUN pip install --no-cache-dir --upgrade pip setuptools wheel

# requirements.txt 복사
COPY requirements.txt .

# 의존성 설치 (단계별로 설치하여 문제 지점 파악)
# 1. 기본 패키지 먼저 설치
RUN pip install --no-cache-dir \
    numpy>=1.24.0 \
    pandas>=1.5.0 \
    openpyxl>=3.1.0 \
    scikit-learn>=1.3.0 \
    tqdm>=4.65.0 \
    flask>=3.0.0 \
    pillow>=10.0.0

# 2. torch 설치 (CPU 버전, 더 작고 빠름)
RUN pip install --no-cache-dir torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# 3. 나머지 패키지 설치
RUN pip install --no-cache-dir \
    transformers>=4.30.0 \
    datasets>=2.12.0 \
    accelerate>=0.20.0 \
    evaluate>=0.4.0 \
    openai>=1.0.0 \
    sentence-transformers>=2.2.0

# 애플리케이션 코드 복사
COPY . .

# 포트 노출
EXPOSE 8000

# 애플리케이션 실행
CMD ["python", "web_chatbot.py"]

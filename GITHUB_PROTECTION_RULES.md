# 🚨 GitHub 보호 규칙 위반 오류

## ❌ 오류: `push declined due to repository rule violations`

### 원인
- GitHub 저장소에 **보호 규칙**(branch protection rules)이 설정되어 있음
- 강제 푸시(`git push -f`)가 차단됨
- 기존 커밋 히스토리를 덮어쓰기할 수 없음

## ✅ 해결 방법

### 방법 1: 새로운 브랜치로 푸시 (권장)

```powershell
# 새로운 브랜치 생성
git checkout -b update-ktr-chatbot

# 푸시
git push origin update-ktr-chatbot

# GitHub에서 Pull Request 생성
# Settings > Branches에서 PR 승인 후 merge
```

### 방법 2: 기존 브랜치의 마지막에 추가

```powershell
# 원격 저장소의 최신 내용 가져오기
git fetch origin main

# 로컬과 병합
git merge origin/main

# 일반 푸시 (강제 푸시 아님)
git push origin main
```

### 방법 3: GitHub에서 직접 파일 업로드

1. GitHub 웹사이트에서 파일 직접 업로드
2. 또는 GitHub Desktop 사용

### 방법 4: 저장소 보호 규칙 비활성화 (관리자만 가능)

GitHub 웹사이트에서:
1. Settings > Branches 이동
2. Branch protection rule 제거 또는 수정
3. 강제 푸시 허용 설정

## 🔍 원격 저장소 확인

```powershell
# 원격 저장소의 커밋 확인
git fetch origin
git log origin/main

# 로컬과 원격 차이 확인
git log main..origin/main
git log origin/main..main
```

## 🚀 권장 해결 방법

### 1단계: 새로운 브랜치 생성

```powershell
# 현재 상태 확인
git status

# 새로운 브랜치 생성
git checkout -b update-ktr-chatbot

# 커밋 확인
git log

# 새로운 브랜치로 푸시
git push origin update-ktr-chatbot
```

### 2단계: GitHub에서 Pull Request

1. GitHub 웹사이트 접속
2. `update-ktr-chatbot` 브랜치 선택
3. "Compare & pull request" 클릭
4. PR 생성 및 승인
5. merge 하여 main 브랜치 업데이트

## 🎯 가장 간단한 방법

### 현재 커밋을 파일로 백업 후 재업로드

```powershell
# 현재 상태 확인
git status
git log

# 모든 파일을 압축
Compress-Archive -Path * -DestinationPath backup-ktrGPT.zip

# GitHub에서 직접 업로드하거나
# Backup 폴더로 이동
Move-Item * -Destination ../ktrGPT-backup/
```

## 🔄 완전 재시작 (권장)

```powershell
# 새로운 디렉토리에서 시작
cd ..
New-Item -ItemType Directory -Name ktrGPT-new
cd ktrGPT-new

# 파일 복사 (packages 제외)
Copy-Item ..\ktrGPT\* -Exclude packages,packages.zip -Recurse

# Git 초기화
git init -b main
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 파일 추가 및 커밋
git add .
git commit -m "Updated: KTR 챗봇 시스템"

# 새로운 브랜치로 푸시
git push origin main:update-ktr-chatbot
```

## 💡 GitHub 웹에서 직접 수정

1. GitHub 저장소 페이지 접속
2. "Upload files" 또는 "Add file" 사용
3. 대용량 파일 제외하고 업로드
4. 커밋 메시지 작성 후 커밋

---

**권장: 새로운 브랜치 생성 후 Pull Request 방식으로 진행하세요!**


# 🚀 GitHub 새 브랜치로 업로드 완전 가이드

## 📋 전체 순서

```
1. 현재 상태 확인
2. 큰 파일 제거
3. Git 초기화
4. 원격 저장소 연결
5. 새 브랜치 생성
6. 파일 추가 및 커밋
7. 새 브랜치로 푸시
8. Pull Request 생성
9. Merge
```

---

## 🎯 단계별 실행

### 1단계: 현재 상태 확인

```powershell
# PowerShell에서 실행
cd C:\Users\user\Desktop\Work\ktrGPT

# 큰 파일 확인
Get-ChildItem -Recurse | Where-Object {$_.Length -gt 100MB}
```

### 2단계: 큰 파일 제거

```powershell
# packages 폴더 제거
if (Test-Path packages) { Remove-Item -Recurse -Force packages }

# packages.zip 제거
if (Test-Path packages.zip) { Remove-Item -Force packages.zip }

# 확인
Get-ChildItem | Where-Object {$_.Length -gt 100MB}
```

### 3단계: Git 초기화

```powershell
# 기존 Git 삭제
if (Test-Path .git) { Remove-Item -Recurse -Force .git }

# Git 재초기화
git init -b main

# 원격 저장소 연결
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git
```

### 4단계: 파일 추가 및 커밋

```powershell
# 모든 파일 추가 (.gitignore 적용됨)
git add .

# 커밋
git commit -m "Initial commit: KTR 챗봇 시스템"
```

### 5단계: 새 브랜치 생성 및 푸시

```powershell
# 새로운 브랜치 생성
git checkout -b update-ktr-chatbot

# 새 브랜치로 푸시
git push -u origin update-ktr-chatbot
```

---

## 🚀 한 번에 실행 (복사해서 붙여넣기)

```powershell
# 1. 프로젝트 폴더로 이동
cd C:\Users\user\Desktop\Work\ktrGPT

# 2. 큰 파일 제거
if (Test-Path packages) { Remove-Item -Recurse -Force packages }
if (Test-Path packages.zip) { Remove-Item -Force packages.zip }

# 3. Git 재초기화
if (Test-Path .git) { Remove-Item -Recurse -Force .git }
git init -b main

# 4. 원격 저장소 연결
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 5. 파일 추가 및 커밋
git add .
git commit -m "Initial commit: KTR 챗봇 시스템"

# 6. 새 브랜치 생성 및 푸시
git checkout -b update-ktr-chatbot
git push -u origin update-ktr-chatbot
```

---

## 📝 확인 사항

### Git 상태 확인

```powershell
# 상태 확인
git status

# 브랜치 확인
git branch

# 커밋 확인
git log --oneline

# 원격 저장소 확인
git remote -v
```

### 큰 파일 제외 확인

```powershell
# 스테이징된 파일 확인
git ls-files | ForEach-Object {
    $size = (Get-Item $_ -ErrorAction SilentlyContinue).Length
    if ($size -gt 100MB) {
        Write-Host "⚠️ 큰 파일: $_ ($([math]::Round($size/1MB, 2)) MB)"
    }
}
```

---

## 🌐 GitHub에서 Pull Request 생성

### 1. GitHub 웹사이트 접속
```
https://github.com/SUNMOKKIM/ktrGPT
```

### 2. 브랜치 선택 및 PR 생성
1. "update-ktr-chatbot" 브랜치 클릭
2. "Compare & pull request" 버튼 클릭
3. 제목 및 설명 작성
4. "Create pull request" 클릭

### 3. PR 승인 및 Merge
1. PR 페이지에서 코드 리뷰
2. "Merge pull request" 클릭
3. "Confirm merge" 클릭
4. main 브랜치 업데이트 완료!

---

## ✅ 완료 후 확인

```powershell
# 로컬을 원격과 동기화
git fetch origin
git checkout main
git pull origin main

# 업데이트 확인
git log --oneline -5
```

---

## 🐛 문제 해결

### 푸시 실패 시

```powershell
# 원격 저장소 확인
git remote -v

# 원격 저장소 다시 설정
git remote remove origin
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 다시 푸시
git push -u origin update-ktr-chatbot
```

### 브랜치 이미 존재 시

```powershell
# 브랜치 삭제 후 재생성
git branch -D update-ktr-chatbot
git checkout -b update-ktr-chatbot
git push -u origin update-ktr-chatbot
```

---

## 🎉 완료!

이제 GitHub에 새 브랜치로 업로드되었습니다!

**다음 단계**: GitHub 웹사이트에서 Pull Request 생성 → 승인 → Merge


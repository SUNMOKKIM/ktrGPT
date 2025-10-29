# 🚨 Git 브랜치/커밋 오류 해결

## ❌ 오류: `src refspec main does not match any`

### 원인
- 커밋이 없어서 `main` 브랜치가 존재하지 않음
- 파일을 추가하고 커밋하지 않음

## ✅ 해결 방법

### 1단계: 현재 상태 확인

```powershell
# Git 상태 확인
git status

# 브랜치 확인
git branch

# 커밋 확인
git log
```

### 2단계: 파일 추가 및 커밋

```powershell
# 모든 파일 추가 (.gitignore 제외)
git add .

# 커밋
git commit -m "Initial commit: KTR 챗봇 시스템"
```

### 3단계: 브랜치 확인 및 푸시

```powershell
# 브랜치 확인 (이제 main 브랜치 생성됨)
git branch

# 푸시
git push -f origin main
```

## 🚀 한 번에 해결

```powershell
# 파일 추가
git add .

# 커밋
git commit -m "Initial commit: KTR 챗봇 시스템"

# 브랜치 이름 확인 및 설정
git branch
git branch -M main

# 푸시
git push -f origin main
```

## 🔍 진단 명령어

### Git 상태 확인

```powershell
# Git 상태
git status

# 스테이징된 파일 확인
git diff --cached --name-only

# 브랜치 확인
git branch -a
```

### 파일 확인

```powershell
# 추가된 파일 확인
git ls-files

# 큰 파일 확인
git ls-files | ForEach-Object {
    $file = $_
    $size = (Get-Item $file -ErrorAction SilentlyContinue).Length
    if ($size -gt 100MB) {
        Write-Host "$file : $([math]::Round($size/1MB, 2)) MB"
    }
}
```

## 🎯 권장 실행 순서

```powershell
# 1. Git 상태 확인
git status

# 2. 파일 추가
git add .

# 3. 커밋
git commit -m "Initial commit: KTR 챗봇 시스템"

# 4. 브랜치 확인
git branch

# 5. 푸시
git push -f origin main
```

## ⚠️ 주의사항

### 강제 푸시 전 확인

```powershell
# 큰 파일 확인 (100MB 이상)
Get-ChildItem -Recurse | Where-Object {$_.Length -gt 100MB}

# .gitignore 확인
cat .gitignore
```

### 안전한 푸시

```powershell
# 일반 푸시 먼저 시도
git push origin main

# 안 되면 강제 푸시
git push -f origin main
```

## 🔄 완전 재시작 (필요시)

```powershell
# Git 삭제
Remove-Item -Recurse -Force .git

# 재초기화
git init

# 원격 저장소
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 파일 추가
git add .

# 커밋
git commit -m "Initial commit: KTR 챗봇 시스템"

# 푸시
git push -f origin main
```

---

**먼저 `git add .`와 `git commit`을 실행하세요!**


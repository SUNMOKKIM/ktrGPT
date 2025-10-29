# 🚨 Git 히스토리에서 큰 파일 제거

## ❌ 문제

파일을 삭제했지만 **Git 히스토리**에 남아있어서 여전히 오류 발생!

## ✅ 해결 방법

### 방법 1: Git 히스토리에서 완전 제거 (권장)

```powershell
# Git 히스토리에서 packages.zip 완전 제거
git filter-branch --force --index-filter "git rm --cached --ignore-unmatch packages.zip" --prune-empty --tag-name-filter cat -- --all

# Git 히스토리에서 packages/ 폴더 완전 제거
git filter-branch --force --index-filter "git rm -r --cached --ignore-unmatch packages/" --prune-empty --tag-name-filter cat -- --all

# 강제 푸시
git push -f origin main
```

### 방법 2: BFG Repo-Cleaner 사용 (더 빠름)

```powershell
# BFG 다운로드 필요
# https://rtyley.github.io/bfg-repo-cleaner/

# 큰 파일 제거
java -jar bfg.jar --strip-blobs-bigger-than 100M .

# 정리
git reflog expire --expire=now --all
git gc --prune=now --aggressive

# 강제 푸시
git push -f origin main
```

### 방법 3: 완전 재시작 (가장 간단)

```powershell
# 모든 Git 히스토리 삭제
Remove-Item -Recurse -Force .git

# Git 재초기화
git init

# 원격 저장소 추가
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 큰 파일 제외된 상태로 추가
git add .

# 커밋
git commit -m "Initial commit: KTR 챗봇 시스템"

# 강제 푸시
git push -f origin main
```

## 🚀 권장 방법: 완전 재시작

가장 간단하고 확실한 방법:

```powershell
# 1. .git 폴더 삭제
Remove-Item -Recurse -Force .git

# 2. 큰 파일들 제거 (이미 .gitignore에 있음)
# packages/ 폴더와 packages.zip는 자동 제외됨

# 3. Git 재초기화
git init

# 4. 원격 저장소 추가
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 5. 모든 파일 추가 (.gitignore 제외)
git add .

# 6. 커밋
git commit -m "Initial commit: KTR 챗봇 시스템"

# 7. 강제 푸시
git push -f origin main
```

## 🔍 추가 확인

### 큰 파일 확인

```powershell
# 100MB 이상 파일 확인
Get-ChildItem -Recurse | Where-Object {$_.Length -gt 100MB}

# Git에서 추적 중인 큰 파일 확인
git ls-files | ForEach-Object {if ((Get-Item $_).Length -gt 100MB) {$_}}
```

### .gitignore 확인

```powershell
# .gitignore 내용 확인
cat .gitignore | Select-String "packages"
```

## ⚠️ 주의사항

### Git 히스토리 완전 삭제 시

- **이전 커밋 히스토리가 모두 사라짐**
- **협업 중이면 팀원에게 알림 필요**
- **백업 권장**

### 강제 푸시 후

```powershell
# 로컬 리포지토리 다시 클론 (선택)
cd ..
Remove-Item -Recurse -Force ktrGPT
git clone https://github.com/SUNMOKKIM/ktrGPT.git
```

## 🎯 최종 권장 명령어

```powershell
# 완전 재시작
Remove-Item -Recurse -Force .git
git init
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git
git add .
git commit -m "Initial commit: KTR 챗봇 시스템"
git push -f origin main
```

---

**이 방법으로 Git 히스토리에서 큰 파일이 완전히 제거됩니다!**


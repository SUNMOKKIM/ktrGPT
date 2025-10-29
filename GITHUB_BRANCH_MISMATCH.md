# 🔧 Git 브랜치 이름 불일치 해결

## ❌ 문제

- **로컬 브랜치**: `master`
- **원격 브랜치**: `main`
- **브랜치 이름 불일치 오류 발생**

## ✅ 해결 방법

### 방법 1: 로컬 브랜치를 main으로 변경 (권장)

```powershell
# 현재 master 브랜치를 main으로 변경
git branch -M main

# 푸시
git push -f origin main
```

### 방법 2: master로 푸시

```powershell
# master 브랜치로 푸시
git push -f origin master
```

### 방법 3: 원격 저장소의 기본 브랜치를 master로 변경

```powershell
# GitHub에서 main 브랜치 삭제 후 master 사용
git push -f origin master
```

## 🚀 권장 방법 (한 번에 해결)

```powershell
# 브랜치 이름 변경
git branch -M main

# 푸시
git push -f origin main
```

## 🔍 현재 상태 확인

```powershell
# 로컬 브랜치 확인
git branch

# 원격 브랜치 확인
git branch -r

# 모든 브랜치 확인
git branch -a
```

## 📝 브랜치 이름 설정 (앞으로 방지)

```powershell
# Git 기본 브랜치 이름을 main으로 설정
git config --global init.defaultBranch main

# 확인
git config --global init.defaultBranch
```

## 🎯 빠른 해결

```powershell
# 한 줄로 해결
git branch -M main && git push -f origin main
```

## 🔄 완전 재시작 (필요시)

```powershell
# Git 삭제
Remove-Item -Recurse -Force .git

# 새로 시작
git init -b main
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git
git add .
git commit -m "Initial commit: KTR 챗봇 시스템"
git push -f origin main
```

---

**`git branch -M main` 명령어로 브랜치 이름을 변경하세요!**


# 🔧 Git 원격 저장소 오류 해결

## ❌ 오류: `remote origin already exists`

### 원인
- 이미 `origin`이라는 이름의 원격 저장소가 설정되어 있음
- 기존 저장소를 삭제했지만 로컬 Git 설정은 남아있음

## ✅ 해결 방법

### 방법 1: 기존 원격 저장소 제거 후 재추가 (권장)

```powershell
# 기존 원격 저장소 제거
git remote remove origin

# 새 원격 저장소 추가
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 확인
git remote -v
```

### 방법 2: 원격 저장소 URL 변경

```powershell
# 기존 원격 저장소 URL 변경
git remote set-url origin https://github.com/SUNMOKKIM/ktrGPT.git

# 확인
git remote -v
```

## 🚀 한 번에 해결

```powershell
# 기존 원격 저장소 제거
git remote remove origin

# 새 원격 저장소 추가
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 파일 추가 및 커밋
git add .
git commit -m "Initial commit: KTR 챗봇 시스템"

# 푸시
git push -u origin main
```

## 🔍 현재 상태 확인

```powershell
# 원격 저장소 확인
git remote -v

# Git 상태 확인
git status

# 브랜치 확인
git branch
```

## 🎯 완전 재시작 (필요시)

```powershell
# Git 완전 삭제
Remove-Item -Recurse -Force .git

# Git 재초기화
git init -b main

# 원격 저장소 추가
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 파일 추가 및 커밋
git add .
git commit -m "Initial commit: KTR 챗봇 시스템"

# 푸시
git push -u origin main
```

---

**`git remote remove origin` 명령어를 먼저 실행하세요!**


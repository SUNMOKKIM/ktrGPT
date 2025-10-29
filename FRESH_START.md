# 🚨 Git 히스토리 완전 삭제 필요

## ❌ 문제
Git 히스토리에 API 키가 남아있어서 계속 차단됩니다.

## ✅ 해결: 완전히 새로운 저장소 생성

### 1단계: GitHub에서 기존 저장소 삭제
1. https://github.com/SUNMOKKIM/ktrGPT 접속
2. Settings → Danger Zone → Delete this repository
3. 저장소 이름 입력 후 삭제

### 2단계: 새 저장소 생성
1. https://github.com/new 접속
2. Repository name: `ktrGPT`
3. Description: `KTR 지식 챗봇 시스템`
4. **체크박스 모두 해제** (README, .gitignore, license)
5. Create repository 클릭

### 3단계: 로컬에서 완전 재시작

```powershell
# Git 완전 삭제
Remove-Item -Recurse -Force .git

# Git 재초기화
git init -b main

# 원격 저장소 연결
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 파일 추가
git add .

# 커밋
git commit -m "Initial commit: KTR 챗봇 시스템"

# 푸시
git push -u origin main
```

## 🎯 한 번에 실행

```powershell
# Git 완전 삭제 및 재시작
cd C:\Users\user\Desktop\Work\ktrGPT
Remove-Item -Recurse -Force .git
git init -b main
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git
git add .
git commit -m "Initial commit: KTR 챗봇 시스템"
git push -u origin main
```

## ✅ 완료!

이제 깨끗한 새 저장소가 생성됩니다!

---

**GitHub에서 저장소 삭제 → 새 저장소 생성 → 위 명령어 실행**


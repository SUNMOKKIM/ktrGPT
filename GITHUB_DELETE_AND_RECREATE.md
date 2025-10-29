# 🗑️ GitHub 저장소 삭제 후 재생성 가이드

## 📋 전체 순서

```
1. GitHub에서 기존 저장소 삭제
2. 로컬에서 Git 초기화
3. 큰 파일 제거
4. 새 저장소 생성
5. 파일 업로드
```

---

## 🌐 1단계: GitHub에서 기존 저장소 삭제

### GitHub 웹사이트에서 삭제

1. **GitHub 로그인**
   ```
   https://github.com/SUNMOKKIM
   ```

2. **ktrGPT 저장소 선택**
   ```
   https://github.com/SUNMOKKIM/ktrGPT
   ```

3. **Settings 이동**
   - 저장소 페이지에서 "Settings" 탭 클릭

4. **저장소 삭제**
   - 맨 아래 "Danger Zone" 섹션으로 스크롤
   - "Delete this repository" 클릭
   - 저장소 이름 입력: `SUNMOKKIM/ktrGPT`
   - "I understand the consequences, delete this repository" 클릭

---

## 💻 2단계: 로컬에서 Git 초기화

```powershell
# 프로젝트 폴더로 이동
cd C:\Users\user\Desktop\Work\ktrGPT

# 기존 Git 삭제
if (Test-Path .git) { Remove-Item -Recurse -Force .git }

# 큰 파일 제거
if (Test-Path packages) { Remove-Item -Recurse -Force packages }
if (Test-Path packages.zip) { Remove-Item -Force packages.zip }

# Git 재초기화
git init -b main
```

---

## 🌐 3단계: GitHub에서 새 저장소 생성

### 새 저장소 생성

1. **GitHub 새 저장소 페이지**
   ```
   https://github.com/new
   ```

2. **저장소 정보 입력**
   - Repository name: `ktrGPT`
   - Description: `KTR 지식 챗봇 시스템`
   - Public/Private 선택
   - **"Add a README file" 체크 해제**
   - **"Add .gitignore" 체크 해제**
   - **"Choose a license" 체크 해제**

3. **"Create repository" 클릭**

---

## 🚀 4단계: 로컬에서 새 저장소 연결 및 업로드

```powershell
# 원격 저장소 연결
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 모든 파일 추가
git add .

# 커밋
git commit -m "Initial commit: KTR 챗봇 시스템"

# 푸시
git push -u origin main
```

---

## 🎯 한 번에 실행 (복사해서 붙여넣기)

```powershell
# 1. 프로젝트 폴더로 이동
cd C:\Users\user\Desktop\Work\ktrGPT

# 2. 기존 Git 삭제
if (Test-Path .git) { Remove-Item -Recurse -Force .git }

# 3. 큰 파일 제거
if (Test-Path packages) { Remove-Item -Recurse -Force packages }
if (Test-Path packages.zip) { Remove-Item -Force packages.zip }

# 4. Git 재초기화
git init -b main

# 5. 원격 저장소 연결
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 6. 파일 추가 및 커밋
git add .
git commit -m "Initial commit: KTR 챗봇 시스템"

# 7. 푸시
git push -u origin main
```

---

## ✅ 완료 후 확인

### GitHub에서 확인
1. 저장소 페이지 접속: `https://github.com/SUNMOKKIM/ktrGPT`
2. 파일 목록 확인
3. README.md 내용 확인

### 로컬에서 확인
```powershell
# Git 상태 확인
git status

# 브랜치 확인
git branch

# 커밋 확인
git log --oneline
```

---

## 🐛 문제 해결

### 푸시 실패 시
```powershell
# 원격 저장소 확인
git remote -v

# 원격 저장소 재설정
git remote remove origin
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 다시 푸시
git push -u origin main
```

### 인증 오류 시
```powershell
# 사용자 정보 확인
git config --global user.name
git config --global user.email

# 설정 (필요시)
git config --global user.name "SUNMOKKIM"
git config --global user.email "your-email@example.com"
```

---

## 🎉 완료!

이제 깨끗한 새 저장소가 생성되었습니다!

**저장소 URL**: `https://github.com/SUNMOKKIM/ktrGPT`


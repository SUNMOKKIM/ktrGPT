# 🚨 GitHub 푸시 오류 해결

## ❌ 오류: `failed to push some refs`

### 원인 분석

1. **원격 저장소에 로컬에 없는 커밋이 있음**
2. **브랜치 이름 불일치** (main vs master)
3. **권한 문제**
4. **인증 문제**

## ✅ 해결 방법

### 방법 1: 강제 푸시 (가장 간단)

```bash
# 강제 푸시로 해결
git push -f origin main
```

**⚠️ 주의:** 기존 저장소 내용이 완전히 덮어써집니다!

### 방법 2: 브랜치 이름 확인 및 수정

```bash
# 현재 브랜치 확인
git branch

# 원격 저장소 브랜치 확인
git branch -r

# main 브랜치로 변경 (필요시)
git branch -M main

# 푸시
git push -u origin main
```

### 방법 3: 원격 저장소 강제 업데이트

```bash
# 원격 저장소 내용 가져오기
git fetch origin

# 로컬을 원격과 동기화
git reset --hard origin/main

# 다시 푸시
git push origin main
```

### 방법 4: 완전 재시작

```bash
# 기존 원격 저장소 제거
git remote remove origin

# 새로 추가
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git

# 강제 푸시
git push -f origin main
```

## 🔍 상세 진단

### 현재 상태 확인

```bash
# Git 상태 확인
git status

# 원격 저장소 확인
git remote -v

# 브랜치 확인
git branch -a

# 커밋 히스토리 확인
git log --oneline -5
```

### 오류 메시지 확인

```bash
# 상세 오류 메시지 보기
git push origin main --verbose
```

## 🚀 권장 해결 순서

### 1단계: 강제 푸시 시도

```bash
git push -f origin main
```

### 2단계: 안 되면 브랜치 확인

```bash
# 브랜치 이름 확인
git branch

# main이 아니면 변경
git branch -M main

# 다시 푸시
git push -u origin main
```

### 3단계: 완전 재시작

```bash
# 원격 저장소 재설정
git remote remove origin
git remote add origin https://github.com/SUNMOKKIM/ktrGPT.git
git push -f origin main
```

## 🔐 인증 문제 해결

### GitHub 인증 확인

```bash
# 사용자 정보 확인
git config --global user.name
git config --global user.email

# 설정 (필요시)
git config --global user.name "SUNMOKKIM"
git config --global user.email "your-email@example.com"
```

### Personal Access Token 사용

```bash
# 토큰으로 푸시
git push https://토큰@github.com/SUNMOKKIM/ktrGPT.git main
```

## 📝 성공 확인

푸시 성공 후:

```bash
# 원격 저장소 상태 확인
git remote -v

# 최근 커밋 확인
git log --oneline -3
```

## 🎯 가장 간단한 해결책

```bash
# 한 번에 해결
git push -f origin main
```

이 명령어로 대부분의 푸시 오류가 해결됩니다!

---

**문제가 계속되면 오류 메시지 전체를 알려주세요.**


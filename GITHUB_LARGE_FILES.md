# 🚨 GitHub 파일 크기 제한 오류 해결

## ❌ 오류 원인

GitHub는 단일 파일 크기를 **100MB**로 제한합니다.

**문제 파일:**
- `packages.zip` (233.28 MB)
- `packages/torch-2.9.0-cp311-cp311-win_amd64.whl` (104.25 MB)

## ✅ 해결 방법

### 방법 1: 큰 파일 제거 (권장)

```bash
# 큰 파일들 제거
rm -rf packages/
rm packages.zip

# Git에서도 제거
git rm -r packages/
git rm packages.zip

# 커밋
git add .
git commit -m "Remove large files: packages.zip and packages/"

# 푸시
git push origin main
```

### 방법 2: .gitignore 업데이트 후 재시작

```bash
# .gitignore에 큰 파일 패턴 추가 (이미 완료됨)
echo "packages/" >> .gitignore
echo "packages.zip" >> .gitignore
echo "*.whl" >> .gitignore

# Git 캐시에서 제거
git rm -r --cached packages/
git rm --cached packages.zip

# 커밋
git add .
git commit -m "Update .gitignore: exclude large files"

# 푸시
git push origin main
```

### 방법 3: Git 히스토리에서 완전 제거

```bash
# Git 히스토리에서 큰 파일 완전 제거
git filter-branch --force --index-filter \
  'git rm --cached --ignore-unmatch packages.zip packages/' \
  --prune-empty --tag-name-filter cat -- --all

# 강제 푸시
git push -f origin main
```

## 🔍 현재 상태 확인

```bash
# 큰 파일 확인
find . -type f -size +50M

# Git 상태 확인
git status

# 스테이징된 파일 확인
git diff --cached --name-only
```

## 📝 .gitignore 업데이트 완료

다음 패턴들이 추가되었습니다:

```
# Large files (GitHub 제한)
packages/
packages.zip
*.whl
*.tar
*.gz
*.zip
*.7z
*.rar
```

## 🚀 권장 해결 순서

### 1단계: 큰 파일 제거

```bash
# 파일 시스템에서 제거
rm -rf packages/
rm packages.zip

# Git에서도 제거
git rm -r packages/
git rm packages.zip
```

### 2단계: 커밋 및 푸시

```bash
# 변경사항 커밋
git add .
git commit -m "Remove large files exceeding GitHub limit"

# 푸시
git push origin main
```

### 3단계: 확인

```bash
# 푸시 성공 확인
git status

# GitHub에서 파일 목록 확인
```

## 💡 대안 방법

### Git LFS 사용 (선택사항)

```bash
# Git LFS 설치
git lfs install

# 큰 파일 추적
git lfs track "*.whl"
git lfs track "*.zip"

# .gitattributes 파일 커밋
git add .gitattributes
git commit -m "Add Git LFS tracking"
```

## 🎯 가장 간단한 해결책

```bash
# 큰 파일들 제거
rm -rf packages/
rm packages.zip

# Git에서 제거
git rm -r packages/
git rm packages.zip

# 커밋 및 푸시
git add .
git commit -m "Remove large files"
git push origin main
```

---

**이 방법으로 GitHub 파일 크기 제한 오류가 해결됩니다!**


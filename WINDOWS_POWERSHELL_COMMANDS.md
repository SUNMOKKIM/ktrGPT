# 🪟 Windows PowerShell 명령어

## ❌ Linux 명령어 (작동 안 함)
```bash
rm -rf packages/
rm packages.zip
```

## ✅ Windows PowerShell 명령어

### 파일/폴더 제거

```powershell
# packages 폴더 제거
Remove-Item -Recurse -Force packages/

# packages.zip 파일 제거
Remove-Item -Force packages.zip

# 또는 간단하게
rmdir /s packages
del packages.zip
```

### Git 명령어

```powershell
# Git에서 큰 파일 제거
git rm -r packages/
git rm packages.zip

# 커밋
git add .
git commit -m "Remove large files exceeding GitHub limit"

# 푸시
git push origin main
```

## 🚀 한 번에 실행

```powershell
# 큰 파일들 제거
Remove-Item -Recurse -Force packages/
Remove-Item -Force packages.zip

# Git에서 제거
git rm -r packages/
git rm packages.zip

# 커밋 및 푸시
git add .
git commit -m "Remove large files"
git push origin main
```

## 🔍 확인 명령어

```powershell
# 큰 파일 확인
Get-ChildItem -Recurse | Where-Object {$_.Length -gt 50MB}

# Git 상태 확인
git status

# 폴더 존재 확인
Test-Path packages/
Test-Path packages.zip
```

## 📝 PowerShell vs Bash 비교

| 작업 | Bash (Linux) | PowerShell (Windows) |
|------|-------------|---------------------|
| 폴더 제거 | `rm -rf folder/` | `Remove-Item -Recurse -Force folder/` |
| 파일 제거 | `rm file.txt` | `Remove-Item file.txt` |
| 폴더 생성 | `mkdir folder` | `New-Item -ItemType Directory folder` |
| 파일 복사 | `cp file.txt dest/` | `Copy-Item file.txt dest/` |

## 🎯 권장 명령어

```powershell
# 1. 큰 파일 제거
Remove-Item -Recurse -Force packages/
Remove-Item -Force packages.zip

# 2. Git에서 제거
git rm -r packages/
git rm packages.zip

# 3. 커밋 및 푸시
git add .
git commit -m "Remove large files"
git push origin main
```

---

**Windows PowerShell에서는 `Remove-Item` 명령어를 사용하세요!**


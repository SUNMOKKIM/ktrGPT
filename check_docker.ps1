# Docker Desktop 설치 및 실행 상태 확인 스크립트

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Docker Desktop 상태 확인" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 1. Docker Desktop 설치 여부 확인
Write-Host "[1] Docker Desktop 설치 여부 확인..." -ForegroundColor Yellow
$dockerPath = "C:\Program Files\Docker\Docker\Docker Desktop.exe"
if (Test-Path $dockerPath) {
    Write-Host "  ✅ Docker Desktop이 설치되어 있습니다." -ForegroundColor Green
    Write-Host "     경로: $dockerPath" -ForegroundColor Gray
} else {
    Write-Host "  ❌ Docker Desktop이 설치되어 있지 않습니다." -ForegroundColor Red
    Write-Host "     다운로드: https://www.docker.com/products/docker-desktop/" -ForegroundColor Yellow
    Write-Host ""
    exit 1
}
Write-Host ""

# 2. Docker Desktop 프로세스 확인
Write-Host "[2] Docker Desktop 실행 상태 확인..." -ForegroundColor Yellow
$dockerProcess = Get-Process "Docker Desktop" -ErrorAction SilentlyContinue
if ($dockerProcess) {
    Write-Host "  ✅ Docker Desktop이 실행 중입니다." -ForegroundColor Green
    Write-Host "     PID: $($dockerProcess.Id)" -ForegroundColor Gray
} else {
    Write-Host "  ⚠️  Docker Desktop이 실행되지 않았습니다." -ForegroundColor Yellow
    Write-Host "     시작 메뉴에서 'Docker Desktop'을 실행해주세요." -ForegroundColor Yellow
    Write-Host ""
    
    # 자동 실행 시도
    $response = Read-Host "  Docker Desktop을 지금 실행하시겠습니까? (Y/N)"
    if ($response -eq "Y" -or $response -eq "y") {
        Write-Host "  Docker Desktop을 시작하는 중..." -ForegroundColor Yellow
        Start-Process $dockerPath
        Write-Host "  Docker Desktop이 시작되었습니다. 완전히 시작될 때까지 1-2분 기다려주세요." -ForegroundColor Yellow
        Write-Host ""
        Write-Host "  잠시 후 다시 이 스크립트를 실행하거나 'docker ps' 명령어를 테스트하세요." -ForegroundColor Yellow
        exit 0
    } else {
        Write-Host "  Docker Desktop을 수동으로 실행해주세요." -ForegroundColor Yellow
        exit 1
    }
}
Write-Host ""

# 3. Docker 명령어 테스트
Write-Host "[3] Docker 명령어 테스트..." -ForegroundColor Yellow
try {
    $dockerVersion = docker --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✅ Docker 명령어가 정상 작동합니다." -ForegroundColor Green
        Write-Host "     $dockerVersion" -ForegroundColor Gray
    } else {
        Write-Host "  ❌ Docker 명령어 실행 실패" -ForegroundColor Red
        Write-Host "     $dockerVersion" -ForegroundColor Red
        exit 1
    }
} catch {
    Write-Host "  ❌ Docker 명령어를 찾을 수 없습니다." -ForegroundColor Red
    Write-Host "     PATH 환경 변수를 확인하세요." -ForegroundColor Yellow
    exit 1
}
Write-Host ""

# 4. Docker 데몬 연결 테스트
Write-Host "[4] Docker 데몬 연결 테스트..." -ForegroundColor Yellow
try {
    $dockerPs = docker ps 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✅ Docker 데몬에 정상적으로 연결되었습니다." -ForegroundColor Green
        Write-Host ""
        Write-Host "========================================" -ForegroundColor Green
        Write-Host "모든 확인 완료! Docker를 사용할 수 있습니다." -ForegroundColor Green
        Write-Host "========================================" -ForegroundColor Green
    } else {
        Write-Host "  ❌ Docker 데몬에 연결할 수 없습니다." -ForegroundColor Red
        Write-Host "     에러: $dockerPs" -ForegroundColor Red
        Write-Host ""
        Write-Host "  해결 방법:" -ForegroundColor Yellow
        Write-Host "  1. Docker Desktop이 완전히 시작될 때까지 기다리세요 (1-2분)" -ForegroundColor Yellow
        Write-Host "  2. 시스템 트레이에서 Docker 아이콘이 초록색인지 확인하세요" -ForegroundColor Yellow
        Write-Host "  3. Docker Desktop을 재시작해보세요" -ForegroundColor Yellow
        exit 1
    }
} catch {
    Write-Host "  ❌ Docker 데몬 연결 실패" -ForegroundColor Red
    Write-Host "     $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}
Write-Host ""


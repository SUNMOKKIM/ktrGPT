# -*- coding: utf-8 -*-
"""부서별 폴더 구조 생성 및 데이터 마이그레이션"""
import os
import shutil

# 부서 폴더 생성
departments = ['정보전략실', '총무팀', '인사팀']  # 예시 부서들

for dept in departments:
    dept_path = os.path.join('data', dept)
    if not os.path.exists(dept_path):
        os.makedirs(dept_path)
        print(f"폴더 생성: {dept_path}")
    else:
        print(f"폴더 존재: {dept_path}")

# 기존 data.xlsx를 정보전략실 폴더로 이동
src = os.path.join('data', 'data.xlsx')
dst = os.path.join('data', '정보전략실', 'data.xlsx')

if os.path.exists(src) and not os.path.exists(dst):
    shutil.copy(src, dst)
    print(f"파일 복사: {src} -> {dst}")
elif os.path.exists(dst):
    print(f"파일 이미 존재: {dst}")

print("\n완료!")


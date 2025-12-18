# -*- coding: utf-8 -*-
import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 메인 데이터 파일 확인
print("=== data/data.xlsx ===")
df = pd.read_excel('./data/data.xlsx')
print(f"총 {len(df)}개 행")
print(f"컬럼: {list(df.columns)}")
print()

# 질문만 출력
for i, row in df.iterrows():
    print(f"{i+1}. {row['질문'][:50]}...")


# -*- coding: utf-8 -*-
"""외부 대응/내부업무 카테고리 구조 생성"""
import os
import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 카테고리
categories = ['외부 대응', '내부업무']

# 부서 목록
departments = [
    '기획조정실',
    '행정지원실',
    '재무회계실',
    '정보전략실',
    '적합성연영실',
    '동반성장팀'
]

# 정보전략실 하위 부서
info_sub_departments = ['AX전략TF팀']

# 각 카테고리별 샘플 Q&A 데이터
def get_external_qa(dept_name):
    """외부 대응 Q&A"""
    base_data = {
        '기획조정실': [
            {'질문': '외부 기관 협력 프로젝트 신청 방법', '답변': f'{dept_name} 외부 대응: 외부 기관 협력 프로젝트는 ERP > 기획관리 > 외부협력에서 신청합니다.\n1. 협력 기관 정보 입력\n2. 프로젝트 계획서 제출\n3. 경영진 승인\n문의: 기획조정실 내선 2001'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 외부 대응 챗봇이 답변 가능한 주제:\n- 외부 기관 협력\n- 대외 홍보\n- 외부 행사 참여\n- 외부 문의 대응'}
        ],
        '행정지원실': [
            {'질문': '외부 방문자 접대 절차', '답변': f'{dept_name} 외부 대응: 외부 방문자 접대는 행정지원실에 사전 신청합니다.\n1. 방문자 정보 및 일정 제출\n2. 회의실 예약\n3. 접대비 신청 (필요 시)\n문의: 행정지원실 내선 2101'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 외부 대응 챗봇이 답변 가능한 주제:\n- 외부 방문자 접대\n- 외부 행사 준비\n- 외부 문의 대응'}
        ],
        '재무회계실': [
            {'질문': '외부 계약서 검토', '답변': f'{dept_name} 외부 대응: 외부 계약서 검토는 재무회계실에서 담당합니다.\n- 제출: 계약서 초안 + 계약 요약서\n- 검토 기간: 약 3~5일\n문의: 재무회계실 내선 2201'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 외부 대응 챗봇이 답변 가능한 주제:\n- 외부 계약서 검토\n- 외부 거래 처리\n- 외부 문의 대응'}
        ],
        '정보전략실': [
            {'질문': '외부 시스템 연동 문의', '답변': f'{dept_name} 외부 대응: 외부 시스템 연동은 정보전략실에 문의하세요.\n- 신청: ERP > 정보시스템 > 외부연동신청\n- 검토 기간: 약 1주일\n문의: 정보전략실 내선 2301'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 외부 대응 챗봇이 답변 가능한 주제:\n- 외부 시스템 연동\n- 외부 보안 정책\n- 외부 문의 대응'}
        ],
        'AX전략TF팀': [
            {'질문': '외부 디지털 전환 컨설팅', '답변': f'{dept_name} 외부 대응: 외부 디지털 전환 컨설팅은 AX전략TF팀에서 담당합니다.\n- 신청: AX전략TF팀 직접 문의\n- 검토 후 진행\n문의: AX전략TF팀 내선 2302'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 외부 대응 챗봇이 답변 가능한 주제:\n- 외부 디지털 전환\n- 외부 프로젝트 관리'}
        ],
        '적합성연영실': [
            {'질문': '외부 시험 의뢰 접수', '답변': f'{dept_name} 외부 대응: 외부 시험 의뢰는 ERP > 시험관리 > 외부의뢰에서 신청합니다.\n1. 의뢰 정보 입력\n2. 시료 접수\n3. 시험 진행\n문의: 적합성연영실 내선 2401'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 외부 대응 챗봇이 답변 가능한 주제:\n- 외부 시험 의뢰\n- 외부 문의 대응'}
        ],
        '동반성장팀': [
            {'질문': '외부 중소기업 지원 프로그램', '답변': f'{dept_name} 외부 대응: 외부 중소기업 지원 프로그램은 동반성장팀에서 운영합니다.\n- 신청: 동반성장팀 홈페이지\n- 선정: 심사 후 선정\n문의: 동반성장팀 내선 2501'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 외부 대응 챗봇이 답변 가능한 주제:\n- 외부 중소기업 지원\n- 외부 협력사 관리'}
        ]
    }
    return base_data.get(dept_name, [{'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 외부 대응 챗봇입니다.'}])

def get_internal_qa(dept_name):
    """내부업무 Q&A"""
    base_data = {
        '기획조정실': [
            {'질문': '경영계획 수립 절차', '답변': f'{dept_name} 내부업무: 경영계획 수립은 매년 10월부터 시작됩니다.\n1. 본부별 계획안 제출 (10월 말)\n2. 기획조정실 검토 및 조정 (11월)\n3. 경영진 보고 및 승인 (12월)\n4. 최종 확정 및 배포 (익년 1월)'},
            {'질문': 'KPI 설정 방법', '답변': f'{dept_name} 내부업무: KPI는 부서별 핵심 성과 지표를 설정합니다.\n- 설정 시기: 연간 계획 수립 시\n- 설정 기준: SMART 원칙\n문의: 기획조정실 내선 2001'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 내부업무 챗봇이 답변 가능한 주제:\n- 경영계획 수립\n- KPI 설정 및 관리\n- 성과평가\n- 전략 수립'}
        ],
        '행정지원실': [
            {'질문': '비품 신청 방법', '답변': f'{dept_name} 내부업무: ERP > 행정관리 > 비품신청 메뉴에서 신청합니다.\n1. 필요한 비품 선택\n2. 수량 및 사유 입력\n3. 결재 요청\n※ 10만원 이상은 실장 승인 필요'},
            {'질문': '회의실 예약', '답변': f'{dept_name} 내부업무: 그룹웨어 > 자원예약 > 회의실에서 예약합니다.\n- 최대 2주 전부터 예약 가능\n- 2시간 이상 사용 시 사유 기재 필수'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 내부업무 챗봇이 답변 가능한 주제:\n- 비품/사무용품 신청\n- 회의실/차량 예약\n- 명함 신청\n- 택배/우편물'}
        ],
        '재무회계실': [
            {'질문': '경비 청구 방법', '답변': f'{dept_name} 내부업무: ERP > 재무관리 > 경비신청에서 신청합니다.\n1. 경비 항목 선택\n2. 영수증 첨부 (필수)\n3. 결재 요청\n4. 승인 후 급여일에 지급'},
            {'질문': '법인카드 사용', '답변': f'{dept_name} 내부업무: 법인카드는 업무 관련 지출에만 사용 가능합니다.\n- 신청: 재무회계실에 신청서 제출\n- 사용 한도: 직급별 차등'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 내부업무 챗봇이 답변 가능한 주제:\n- 경비 청구\n- 법인카드 사용\n- 예산 신청 및 관리\n- 계약서 검토'}
        ],
        '정보전략실': [
            {'질문': '시스템 계정 생성', '답변': f'{dept_name} 내부업무: 시스템 계정 생성은 정보전략실에서 담당합니다.\n- 신청: ERP > 정보시스템 > 계정신청\n- 필요 정보: 이름, 부서, 직급, 사용 시스템\n- 처리 기간: 신청일 기준 1~2일'},
            {'질문': 'MIS 설치해주세요', '답변': f'{dept_name} 내부업무: MIS 설치 - 그룹웨어 게시판 > KTR 정보 > 203번 게시글([프로그램] MIS(화학물질관리시스템) 설치 안내) 참고'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 내부업무 챗봇이 답변 가능한 주제:\n- 시스템 계정 생성/관리\n- MIS/EIIS 설치\n- 비밀번호 초기화\n- 네트워크 문의'}
        ],
        'AX전략TF팀': [
            {'질문': 'AX 전략 수립', '답변': f'{dept_name} 내부업무: AX 전략은 연간 단위로 수립합니다.\n- 수립 시기: 매년 1분기\n- 수립 절차: 현황 분석 → 목표 설정 → 실행 계획\n문의: AX전략TF팀 내선 2302'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 내부업무 챗봇이 답변 가능한 주제:\n- AX 전략 수립\n- AX 프로젝트 관리\n- 디지털 전환 전략'}
        ],
        '적합성연영실': [
            {'질문': '시험 의뢰 절차', '답변': f'{dept_name} 내부업무: 시험 의뢰는 ERP > 시험관리 > 시험의뢰에서 신청합니다.\n1. 의뢰 정보 입력 (시료 정보, 시험 항목)\n2. 시료 접수\n3. 시험 진행 (의뢰일 기준 5~10일)\n4. 결과 보고서 발급'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 내부업무 챗봇이 답변 가능한 주제:\n- 시험 의뢰 절차\n- 시험 결과 조회\n- 시험 일정 안내'}
        ],
        '동반성장팀': [
            {'질문': '중소기업 지원 프로그램', '답변': f'{dept_name} 내부업무: 중소기업 지원 프로그램은 연간 운영됩니다.\n- 프로그램 종류: 기술지원, 컨설팅, 교육\n- 신청: 동반성장팀 홈페이지 또는 직접 문의'},
            {'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 내부업무 챗봇이 답변 가능한 주제:\n- 중소기업 지원 프로그램\n- 기술 이전\n- 협력사 관리'}
        ]
    }
    return base_data.get(dept_name, [{'질문': '어떤 질문에 대답 가능해?', '답변': f'{dept_name} 내부업무 챗봇입니다.'}])

# 폴더 구조 생성
base_path = "data"

print("=" * 60)
print("외부 대응/내부업무 카테고리 구조 생성 시작")
print("=" * 60)

# 기존 경영기획본부 폴더 백업 (선택사항)
old_path = os.path.join(base_path, "경영기획본부")
if os.path.exists(old_path):
    print(f"\n기존 {old_path} 폴더가 있습니다.")

# 각 카테고리별로 폴더 생성
for category in categories:
    category_path = os.path.join(base_path, category)
    본부_path = os.path.join(category_path, "경영기획본부")
    
    # 경영기획본부 폴더 생성
    os.makedirs(본부_path, exist_ok=True)
    print(f"\n카테고리 생성: {category}")
    
    # 각 부서 폴더 생성 및 데이터 파일 생성
    for dept in departments:
        if dept == '정보전략실':
            # 정보전략실 폴더 생성
            dept_path = os.path.join(본부_path, dept)
            os.makedirs(dept_path, exist_ok=True)
            print(f"  폴더 생성: {category}/경영기획본부/{dept}")
            
            # 외부 대응/내부업무 Q&A 생성
            if category == '외부 대응':
                data = get_external_qa(dept)
            else:
                data = get_internal_qa(dept)
            
            excel_path = os.path.join(dept_path, "data.xlsx")
            df = pd.DataFrame(data)
            df.to_excel(excel_path, index=False)
            print(f"    → 데이터 생성: {excel_path} ({len(data)}개 Q&A)")
            
            # AX전략TF팀 폴더 생성
            for sub_dept in info_sub_departments:
                sub_dept_path = os.path.join(dept_path, sub_dept)
                os.makedirs(sub_dept_path, exist_ok=True)
                print(f"    폴더 생성: {category}/경영기획본부/{dept}/{sub_dept}")
                
                if category == '외부 대응':
                    sub_data = get_external_qa(sub_dept)
                else:
                    sub_data = get_internal_qa(sub_dept)
                
                sub_excel_path = os.path.join(sub_dept_path, "data.xlsx")
                df_sub = pd.DataFrame(sub_data)
                df_sub.to_excel(sub_excel_path, index=False)
                print(f"      → 데이터 생성: {sub_excel_path} ({len(sub_data)}개 Q&A)")
        else:
            # 일반 부서 폴더 생성
            dept_path = os.path.join(본부_path, dept)
            os.makedirs(dept_path, exist_ok=True)
            print(f"  폴더 생성: {category}/경영기획본부/{dept}")
            
            # 외부 대응/내부업무 Q&A 생성
            if category == '외부 대응':
                data = get_external_qa(dept)
            else:
                data = get_internal_qa(dept)
            
            excel_path = os.path.join(dept_path, "data.xlsx")
            df = pd.DataFrame(data)
            df.to_excel(excel_path, index=False)
            print(f"    → 데이터 생성: {excel_path} ({len(data)}개 Q&A)")

print("\n" + "=" * 60)
print("외부 대응/내부업무 카테고리 구조 생성 완료!")
print("=" * 60)
print(f"\n생성된 구조:")
print("data/")
for category in categories:
    print(f"  ├── {category}/")
    print(f"  │   └── 경영기획본부/")
    for dept in departments[:3]:
        print(f"  │       ├── {dept}/")
    print(f"  │       └── ...")


"""
계층적 멀티 부서 챗봇 매니저
계층적 폴더 구조를 인식하여 부서별 챗봇 제공

폴더 구조:
    data/
    └── 경영기획본부/
        ├── 기획조정실/
        │   └── data.xlsx
        ├── 정보전략실/
        │   ├── data.xlsx
        │   └── AX전략TF팀/
        │       └── data.xlsx
        └── ...

사용법:
    manager = DepartmentChatbotManager('./data')
    tree = manager.get_department_tree()  # 계층 구조 반환
    answer = manager.chat('경영기획본부/정보전략실', 'MIS 설치해주세요')
"""
import os
import logging
from typing import List, Dict, Optional, Any
from rag_chatbot_v2 import SemanticRAGChatbot

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DepartmentChatbotManager:
    """계층적 부서별 챗봇을 관리하는 매니저 클래스"""
    
    def __init__(self, data_root: str = './data', enable_logging: bool = True):
        """
        계층적 멀티 부서 챗봇 매니저 초기화
        
        Args:
            data_root: 부서 폴더들이 있는 루트 디렉토리 (기본값: ./data)
            enable_logging: 미답변 질문 로깅 활성화 여부
        
        Process:
            1. data_root 폴더를 재귀적으로 스캔
            2. data.xlsx가 있는 폴더 = 실제 부서로 인식
            3. 각 부서별 SemanticRAGChatbot 인스턴스 생성
            4. 계층 구조 트리 생성 (외부 대응/내부업무 > 경영기획본부 > 부서)
        """
        self.data_root = data_root
        self.enable_logging = enable_logging
        
        # 부서별 챗봇 저장소 {경로: SemanticRAGChatbot}
        # 예: {'외부 대응/경영기획본부/정보전략실': chatbot, ...}
        self.chatbots: Dict[str, SemanticRAGChatbot] = {}
        
        # 부서별 메타데이터 저장소 (초기화 전에도 정보 저장)
        self.department_info: Dict[str, dict] = {}
        
        # 계층 구조 트리
        self.department_tree: Dict[str, Any] = {}
        
        # 부서 폴더 스캔 (챗봇 초기화는 하지 않음 - Lazy Loading)
        self._scan_departments_only()
    
    def _scan_departments_only(self):
        """
        data_root 폴더를 재귀적으로 스캔하여 부서 정보만 수집 (Lazy Loading)
        
        인식 조건:
            - 재귀적으로 모든 하위 폴더 탐색
            - 해당 폴더 안에 data.xlsx 파일 존재 = 실제 부서
            - 챗봇 초기화는 하지 않음 (부서 선택 시 초기화)
        """
        logger.info(f"부서 폴더 스캔 중: {self.data_root} (Lazy Loading 모드)")
        
        if not os.path.exists(self.data_root):
            logger.warning(f"데이터 루트 폴더가 없습니다: {self.data_root}")
            return
        
        # 재귀적으로 스캔 (메타데이터만 수집)
        self._scan_directory_metadata_only(self.data_root, "")
        
        logger.info(f"총 {len(self.department_info)}개 부서 정보 수집 완료 (챗봇은 선택 시 초기화)")
    
    def _scan_directory_metadata_only(self, current_path: str, relative_path: str):
        """
        디렉토리를 재귀적으로 스캔하여 메타데이터만 수집 (챗봇 초기화 없음)
        
        Args:
            current_path: 현재 스캔 중인 절대 경로
            relative_path: data_root 기준 상대 경로
        """
        try:
            items = os.listdir(current_path)
        except PermissionError:
            logger.warning(f"접근 권한 없음: {current_path}")
            return
        
        # data.xlsx가 있는지 확인
        excel_path = os.path.join(current_path, 'data.xlsx')
        has_data = os.path.exists(excel_path)
        
        # 현재 폴더명 추출
        folder_name = os.path.basename(current_path)
        
        # 상대 경로 구성 (data_root 기준)
        # current_path에서 data_root를 제거하여 상대 경로 계산
        try:
            rel_path = os.path.relpath(current_path, self.data_root)
            # Windows 경로 구분자를 /로 통일
            dept_path = rel_path.replace('\\', '/')
        except:
            # 상대 경로 계산 실패 시 기존 방식 사용
            if relative_path:
                dept_path = f"{relative_path}/{folder_name}"
            else:
                dept_path = folder_name
        
        # data.xlsx가 있으면 부서 정보만 저장 (챗봇 초기화는 하지 않음)
        if has_data:
            try:
                # Q&A 개수만 미리 확인 (엑셀 파일 읽기)
                import pandas as pd
                df = pd.read_excel(excel_path)
                qa_count = len(df)
                
                # 로그 파일 경로
                log_path = os.path.join(current_path, 'unanswered_questions.xlsx')
                
                # 메타데이터만 저장
                self.department_info[dept_path] = {
                    'name': folder_name,
                    'path': current_path,
                    'excel_path': excel_path,
                    'log_path': log_path,
                    'qa_count': qa_count,
                    'full_path': dept_path,
                    'initialized': False  # 아직 초기화되지 않음
                }
                
                logger.debug(f"부서 정보 수집: {dept_path} ({qa_count}개 Q&A)")
                
            except Exception as e:
                logger.error(f"부서 정보 수집 실패: {dept_path} - {str(e)}")
        
        # 하위 폴더 재귀 탐색
        for item in items:
            item_path = os.path.join(current_path, item)
            if os.path.isdir(item_path):
                # 하위 폴더 재귀 탐색
                self._scan_directory_metadata_only(item_path, dept_path)
    
    def _scan_directory(self, current_path: str, relative_path: str):
        """
        디렉토리를 재귀적으로 스캔
        
        Args:
            current_path: 현재 스캔 중인 절대 경로
            relative_path: data_root 기준 상대 경로 (예: "경영기획본부/정보전략실")
        """
        try:
            items = os.listdir(current_path)
        except PermissionError:
            logger.warning(f"접근 권한 없음: {current_path}")
            return
        
        # data.xlsx가 있는지 확인
        excel_path = os.path.join(current_path, 'data.xlsx')
        has_data = os.path.exists(excel_path)
        
        # 현재 폴더명 추출
        folder_name = os.path.basename(current_path)
        
        # 상대 경로 구성
        if relative_path:
            dept_path = f"{relative_path}/{folder_name}"
        else:
            dept_path = folder_name
        
        # data.xlsx가 있으면 실제 부서로 인식
        if has_data:
            try:
                logger.info(f"부서 챗봇 초기화: {dept_path}")
                
                # 로그 파일 경로 (부서 폴더 내에 저장)
                log_path = os.path.join(current_path, 'unanswered_questions.xlsx')
                
                chatbot = SemanticRAGChatbot(excel_path, enable_logging=self.enable_logging, log_path=log_path)
                
                self.chatbots[dept_path] = chatbot
                self.department_info[dept_path] = {
                    'name': folder_name,
                    'path': current_path,
                    'excel_path': excel_path,
                    'log_path': log_path,
                    'qa_count': len(chatbot.knowledge_base),
                    'full_path': dept_path
                }
                
                logger.info(f"부서 챗봇 초기화 완료: {dept_path} ({len(chatbot.knowledge_base)}개 Q&A)")
                
            except Exception as e:
                logger.error(f"부서 챗봇 초기화 실패: {dept_path} - {str(e)}")
        
        # 하위 폴더 재귀 탐색
        for item in items:
            item_path = os.path.join(current_path, item)
            if os.path.isdir(item_path):
                # 하위 폴더 재귀 탐색
                self._scan_directory_metadata_only(item_path, dept_path)
    
    def _initialize_chatbot(self, dept_path: str):
        """
        특정 부서 챗봇 초기화 (Lazy Loading)
        
        Args:
            dept_path: 부서 경로
        """
        if dept_path not in self.department_info:
            raise ValueError(f"부서 정보가 없습니다: {dept_path}")
        
        info = self.department_info[dept_path]
        
        # 이미 초기화되었으면 스킵
        if info.get('initialized', False) and dept_path in self.chatbots:
            return
        
        try:
            logger.info(f"부서 챗봇 초기화: {dept_path}")
            
            # 챗봇 초기화
            chatbot = SemanticRAGChatbot(
                info['excel_path'],
                enable_logging=self.enable_logging,
                log_path=info['log_path']
            )
            
            self.chatbots[dept_path] = chatbot
            info['initialized'] = True
            info['qa_count'] = len(chatbot.knowledge_base)  # 실제 Q&A 개수로 업데이트
            
            logger.info(f"부서 챗봇 초기화 완료: {dept_path} ({len(chatbot.knowledge_base)}개 Q&A)")
            
        except Exception as e:
            logger.error(f"부서 챗봇 초기화 실패: {dept_path} - {str(e)}")
            raise
    
    def get_department_tree(self, category: str = None) -> Dict[str, Any]:
        """
        계층적 부서 구조를 트리 형태로 반환
        
        Args:
            category: 특정 카테고리만 조회 ('외부 대응' 또는 '내부업무', None이면 전체)
        
        Returns:
            Dict: 계층 구조 트리
            예: {
                '외부 대응': {
                    'type': 'parent',
                    'children': {
                        '경영기획본부': {
                            'type': 'parent',
                            'children': {
                                '기획조정실': {'type': 'department', 'path': '외부 대응/경영기획본부/기획조정실', 'qa_count': 2},
                                ...
                            }
                        }
                    }
                },
                '내부업무': {...}
            }
        """
        # 카테고리별로 트리 생성
        categories = ['외부 대응', '내부업무']
        if category:
            categories = [category]
        
        tree = {}
        
        # 하위 부서가 있는 부서 경로 찾기
        parent_paths = set()
        for dept_path in self.department_info.keys():
            # 각 부서의 상위 경로들을 parent_paths에 추가
            parts = dept_path.split('/')
            for i in range(1, len(parts)):
                parent_path = '/'.join(parts[:i])
                parent_paths.add(parent_path)
        
        # 카테고리별로 트리 생성
        for cat in categories:
            tree[cat] = {
                'type': 'parent',
                'children': {
                    '경영기획본부': {
                        'type': 'parent',
                        'children': {}
                    }
                }
            }
            
            # 해당 카테고리의 부서만 필터링
            cat_depts = {k: v for k, v in self.department_info.items() if k.startswith(cat)}
            
            # 먼저 모든 부서를 경로 길이로 정렬 (짧은 경로부터)
            sorted_depts = sorted(cat_depts.items(), key=lambda x: len(x[0].split('/')))
            
            current = tree[cat]['children']['경영기획본부']['children']
            
            for dept_path, info in sorted_depts:
                parts = dept_path.split('/')
                
                # 카테고리와 경영기획본부 제거
                if parts[0] in categories:
                    parts = parts[1:]
                if parts and parts[0] == '경영기획본부':
                    parts = parts[1:]
                
                if not parts:
                    continue
                
                # 이 부서가 하위 부서를 가지고 있는지 확인
                has_children = dept_path in parent_paths
                
                # 트리 구조 생성
                temp_current = current
                for i, part in enumerate(parts):
                    is_last = (i == len(parts) - 1)
                    
                    if part not in temp_current:
                        if is_last:
                            # 마지막 부분
                            if has_children:
                                # 하위 부서가 있으면 parent로 표시하고, 자신의 Q&A도 하위에 추가
                                temp_current[part] = {
                                    'type': 'parent',
                                    'children': {
                                        f'{part} Q&A': {
                                            'type': 'department',
                                            'path': dept_path,
                                            'qa_count': info['qa_count'],
                                            'name': info['name']
                                        }
                                    }
                                }
                            else:
                                # 하위 부서가 없으면 department
                                temp_current[part] = {
                                    'type': 'department',
                                    'path': dept_path,
                                    'qa_count': info['qa_count'],
                                    'name': info['name']
                                }
                        else:
                            # 중간 경로면 부모 노드
                            temp_current[part] = {
                                'type': 'parent',
                                'children': {}
                            }
                            temp_current = temp_current[part]['children']
                    else:
                        # 이미 존재하는 경우
                        if temp_current[part].get('type') == 'parent':
                            # 이미 parent면 children으로 이동
                            temp_current = temp_current[part]['children']
                            # 마지막 부분이고 하위 부서가 없는 경우에만 추가
                            if is_last and not has_children:
                                temp_current[part] = {
                                    'type': 'department',
                                    'path': dept_path,
                                    'qa_count': info['qa_count'],
                                    'name': info['name']
                                }
                        elif is_last and has_children:
                            # 이미 department인데 하위가 있다면 parent로 변경하고 자신의 Q&A 추가
                            temp_current[part] = {
                                'type': 'parent',
                                'children': {
                                    f'{part} Q&A': {
                                        'type': 'department',
                                        'path': dept_path,
                                        'qa_count': info['qa_count'],
                                        'name': info['name']
                                    }
                                }
                            }
                            break
                        elif is_last:
                            # 이미 존재하는데 하위가 없으면 그대로 유지
                            pass
        
        return tree
    
    def get_departments(self) -> List[str]:
        """
        사용 가능한 부서 경로 목록 반환
        
        Returns:
            List[str]: 부서 경로 리스트 (예: ['경영기획본부/기획조정실', ...])
        """
        return list(self.chatbots.keys())
    
    def get_department_info(self, department: str = None) -> dict:
        """
        부서 정보 조회
        
        Args:
            department: 특정 부서 경로 (None이면 전체 부서 정보)
        
        Returns:
            dict: 부서 정보 (이름, 경로, Q&A 개수 등)
        """
        if department:
            return self.department_info.get(department, {})
        return self.department_info
    
    def get_all_departments_info(self) -> List[dict]:
        """
        모든 부서 정보를 리스트로 반환 (API용)
        
        Returns:
            List[dict]: [{'name': '기획조정실', 'path': '경영기획본부/기획조정실', 'qa_count': 5}, ...]
        """
        return [
            {
                'name': info['name'],
                'path': dept_path,
                'qa_count': info['qa_count']
            }
            for dept_path, info in self.department_info.items()
        ]
    
    def chat(self, department: str, question: str) -> dict:
        """
        특정 부서 챗봇에 질문하기
        
        Args:
            department: 부서 경로 (예: '경영기획본부/정보전략실')
            question: 사용자 질문
        
        Returns:
            dict: {
                'success': True/False,
                'answer': '답변 내용',
                'department': '부서 경로',
                'error': '오류 메시지' (실패 시)
            }
        """
        # 부서 정보 확인
        if department not in self.department_info:
            return {
                'success': False,
                'error': f"'{department}' 부서를 찾을 수 없습니다.",
                'department': department
            }
        
        # 질문 유효성 확인
        if not question or not question.strip():
            return {
                'success': False,
                'error': '질문을 입력해주세요.',
                'department': department
            }
        
        try:
            # Lazy Loading: 챗봇이 없으면 지금 초기화
            if department not in self.chatbots:
                logger.info(f"Lazy Loading: {department} 챗봇 초기화 중...")
                self._initialize_chatbot(department)
            
            # 해당 부서 챗봇으로 답변 생성
            chatbot = self.chatbots[department]
            answer = chatbot.generate_answer(question)
            
            return {
                'success': True,
                'answer': answer,
                'department': department
            }
            
        except Exception as e:
            logger.error(f"채팅 오류 [{department}]: {str(e)}")
            return {
                'success': False,
                'error': f'오류가 발생했습니다: {str(e)}',
                'department': department
            }
    
    def reload_department(self, department: str) -> bool:
        """
        특정 부서 챗봇 리로드 (엑셀 수정 후 반영)
        
        Args:
            department: 부서 경로
        
        Returns:
            bool: 성공 여부
        """
        if department not in self.department_info:
            logger.warning(f"리로드 실패 - 부서 없음: {department}")
            return False
        
        try:
            excel_path = self.department_info[department]['excel_path']
            log_path = self.department_info[department]['log_path']
            logger.info(f"부서 챗봇 리로드: {department}")
            
            # 새 챗봇 인스턴스 생성 (로그 경로 유지)
            chatbot = SemanticRAGChatbot(excel_path, enable_logging=self.enable_logging, log_path=log_path)
            self.chatbots[department] = chatbot
            self.department_info[department]['qa_count'] = len(chatbot.knowledge_base)
            
            logger.info(f"부서 챗봇 리로드 완료: {department}")
            return True
            
        except Exception as e:
            logger.error(f"리로드 실패 [{department}]: {str(e)}")
            return False
    
    def rescan_departments(self):
        """
        폴더 구조를 다시 스캔하여 새로운 부서를 인식 (실시간 반영용)
        
        기존에 로드된 챗봇은 유지하고, 새로운 부서만 추가됨
        """
        logger.info("부서 폴더 재스캔 시작 (실시간 반영)")
        
        # 기존 부서 정보 백업
        old_departments = set(self.department_info.keys())
        
        # 부서 정보 초기화 및 재스캔
        self.department_info.clear()
        self.department_tree.clear()
        self._scan_departments_only()
        
        # 새로운 부서 확인
        new_departments = set(self.department_info.keys()) - old_departments
        if new_departments:
            logger.info(f"새로운 부서 {len(new_departments)}개 발견: {new_departments}")
        
        logger.info(f"부서 폴더 재스캔 완료 (총 {len(self.department_info)}개 부서)")
    
    def reload_all(self):
        """모든 부서 챗봇 리로드 (폴더 재스캔 포함)"""
        logger.info("전체 부서 리로드 시작")
        self.chatbots.clear()
        self.department_info.clear()
        self.department_tree.clear()
        self._scan_departments_only()
        logger.info("전체 부서 리로드 완료")


# 테스트용 메인 함수
if __name__ == "__main__":
    print("=== 계층적 멀티 부서 챗봇 매니저 테스트 ===\n")
    
    # 매니저 초기화
    manager = DepartmentChatbotManager('./data')
    
    # 계층 구조 출력
    tree = manager.get_department_tree()
    print("계층 구조:")
    import json
    print(json.dumps(tree, indent=2, ensure_ascii=False))
    print()
    
    # 부서 목록 출력
    print(f"인식된 부서: {manager.get_departments()}")
    print()
    
    # 부서별 정보 출력
    for dept_info in manager.get_all_departments_info():
        print(f"  - {dept_info['name']} ({dept_info['path']}): {dept_info['qa_count']}개 Q&A")
    print()
    
    # 테스트 질문
    if manager.get_departments():
        dept = manager.get_departments()[0]
        result = manager.chat(dept, "어떤 질문에 대답 가능해?")
        print(f"[{dept}] 테스트 질문: 어떤 질문에 대답 가능해?")
        print(f"답변: {result.get('answer', '')[:100]}...")

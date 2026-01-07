"""
Flask 기반 멀티 부서 웹 챗봇 서버

주요 기능:
    1. 웹 UI 제공 (/, /logs)
    2. 부서 목록 API (/api/departments)
    3. 계층적 부서 구조 API (/api/department-tree)
    4. 부서별 질문 목록 API (/api/department-questions)
    5. 부서별 채팅 API (/api/chat)
    6. 부서 리로드 API (/api/reload)
    7. 미답변 질문 조회 API (/api/unanswered)
    8. 서버 상태 확인 API (/api/health)

폴더 구조:
    data/
    ├── 외부 대응/
    │   └── 경영기획본부/
    │       ├── 기획조정실/
    │       │   └── data.xlsx
    │       └── ...
    ├── 내부업무/
    │   └── 경영기획본부/
    │       └── ...
    └── ... (폴더만 만들면 자동 인식!)

실행 방법:
    python web_chatbot.py
    
접속 URL:
    http://localhost:8000 (메인)
    http://localhost:8000/logs (로그)

특징:
    - 실시간 폴더 스캔: 새 부서 추가 시 자동 반영
    - Lazy Loading: 부서 선택 시 챗봇 초기화
    - 엑셀 수정 자동 반영: 파일 수정 시 자동 재로딩
"""
from flask import Flask, render_template, request, jsonify, send_from_directory
from department_chatbot import DepartmentChatbotManager
import logging
import os

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Flask 앱 생성
app = Flask(__name__)

# 전역 챗봇 매니저 인스턴스
chatbot_manager = None


def initialize_chatbot():
    """
    멀티 부서 챗봇 매니저 초기화
    
    기능:
        1. data/ 폴더 스캔
        2. 각 부서별 data.xlsx 파일 로딩
        3. 부서별 SemanticRAGChatbot 인스턴스 생성
    
    Raises:
        Exception: 초기화 실패 시
    """
    global chatbot_manager
    try:
        logger.info("멀티 부서 챗봇 매니저 초기화 중...")
        chatbot_manager = DepartmentChatbotManager('./data')
        logger.info(f"챗봇 매니저 초기화 완료 - {len(chatbot_manager.get_departments())}개 부서")
    except Exception as e:
        logger.error(f"챗봇 매니저 초기화 실패: {str(e)}")
        raise


@app.route('/')
def index():
    """
    메인 챗봇 페이지
    
    Returns:
        HTML: templates/index.html 렌더링
    """
    return render_template('index.html')


@app.route('/api/departments')
def get_departments():
    """
    부서 목록 조회 API (평면 구조, 실시간 폴더 스캔)
    
    Returns:
        JSON: {
            "success": true,
            "departments": [
                {"name": "기획조정실", "path": "경영기획본부/기획조정실", "qa_count": 5},
                ...
            ]
        }
    """
    try:
        # 실시간으로 폴더 구조 재스캔 (새로운 부서 반영)
        chatbot_manager.rescan_departments()
        
        departments = chatbot_manager.get_all_departments_info()
        return jsonify({
            'success': True,
            'departments': departments
        })
    except Exception as e:
        logger.error(f"부서 목록 조회 오류: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/department-tree')
def get_department_tree():
    """
    계층적 부서 구조 조회 API (실시간 폴더 스캔)
    
    Returns:
        JSON: {
            "success": true,
            "tree": {
                "경영기획본부": {
                    "type": "parent",
                    "children": {
                        "기획조정실": {"type": "department", "path": "...", "qa_count": 5},
                        ...
                    }
                }
            }
        }
    """
    try:
        # 실시간으로 폴더 구조 재스캔 (새로운 부서 반영)
        chatbot_manager.rescan_departments()
        
        tree = chatbot_manager.get_department_tree()
        return jsonify({
            'success': True,
            'tree': tree
        })
    except Exception as e:
        logger.error(f"부서 트리 조회 오류: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/department-questions')
def get_department_questions():
    """
    부서별 질문 목록 조회 API
    
    Query Parameters:
        department: 부서 경로 (예: "외부 대응/경영기획본부/정보전략실")
    
    Returns:
        JSON: {
            "success": true,
            "questions": ["질문1", "질문2", ...]
        }
    
    Process:
        1. 부서 경로 유효성 검사
        2. 챗봇 인스턴스가 없으면 Lazy Loading으로 초기화
        3. 해당 부서의 모든 질문 리스트 반환
    """
    try:
        department = request.args.get('department', '').strip()
        
        if not department:
            return jsonify({
                'success': False,
                'error': '부서 경로가 필요합니다.'
            })
        
        # 부서 정보 확인
        if department not in chatbot_manager.department_info:
            return jsonify({
                'success': False,
                'error': f'부서를 찾을 수 없습니다: {department}'
            })
        
        # Lazy Loading: 챗봇이 없으면 초기화
        if department not in chatbot_manager.chatbots:
            chatbot_manager._initialize_chatbot(department)
        
        # 질문 목록 반환
        if department in chatbot_manager.chatbots:
            chatbot = chatbot_manager.chatbots[department]
            questions = chatbot.get_all_questions()
            
            return jsonify({
                'success': True,
                'questions': questions
            })
        else:
            return jsonify({
                'success': False,
                'error': f'부서 챗봇 초기화 실패: {department}'
            })
            
    except Exception as e:
        logger.error(f"부서 질문 목록 조회 오류: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        })


@app.route('/api/chat', methods=['POST'])
def chat():
    """
    부서별 채팅 API 엔드포인트
    
    Request JSON:
        {
            "department": "정보전략실",
            "question": "사용자 질문"
        }
    
    Response JSON:
        {
            "success": true/false,
            "answer": "답변 내용" (성공 시),
            "department": "정보전략실",
            "error": "오류 메시지" (실패 시)
        }
    
    Process:
        1. 부서명, 질문 받기
        2. 해당 부서 챗봇으로 의미 검색
        3. 가장 유사한 답변 반환
    """
    try:
        # JSON 데이터에서 부서명, 질문 추출
        data = request.get_json()
        department = data.get('department', '').strip()
        question = data.get('question', '').strip()
        
        # 부서 선택 체크
        if not department:
            return jsonify({
                'success': False,
                'error': '부서를 선택해주세요.'
            })
        
        # 빈 질문 체크
        if not question:
            return jsonify({
                'success': False,
                'error': '질문을 입력해주세요.'
            })
        
        # 챗봇 매니저로 답변 생성
        result = chatbot_manager.chat(department, question)
        
        return jsonify(result)
        
    except Exception as e:
        # 오류 로깅 및 응답
        logger.error(f"채팅 오류: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'오류가 발생했습니다: {str(e)}'
        })


@app.route('/api/reload', methods=['POST'])
def reload_department():
    """
    부서 챗봇 리로드 API (엑셀 수정 후 반영용)
    
    Request JSON:
        {
            "department": "정보전략실"  // 생략 시 전체 리로드
        }
    
    Returns:
        JSON: {"success": true/false, "message": "..."}
    """
    try:
        data = request.get_json() or {}
        department = data.get('department', '').strip()
        
        if department:
            # 특정 부서만 리로드
            success = chatbot_manager.reload_department(department)
            if success:
                return jsonify({
                    'success': True,
                    'message': f"'{department}' 부서 리로드 완료"
                })
            else:
                return jsonify({
                    'success': False,
                    'error': f"'{department}' 부서 리로드 실패"
                })
        else:
            # 전체 리로드
            chatbot_manager.reload_all()
            return jsonify({
                'success': True,
                'message': f"전체 부서 리로드 완료 ({len(chatbot_manager.get_departments())}개 부서)"
            })
            
    except Exception as e:
        logger.error(f"리로드 오류: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        })


@app.route('/api/health')
def health():
    """
    서버 상태 확인 API
    
    Returns:
        JSON: {
            "status": "ok",
            "departments_count": 3,
            "departments": ["정보전략실", "총무팀", ...]
        }
    """
    return jsonify({
        'status': 'ok',
        'departments_count': len(chatbot_manager.get_departments()) if chatbot_manager else 0,
        'departments': chatbot_manager.get_departments() if chatbot_manager else []
    })


@app.route('/api/unanswered')
def get_unanswered():
    """
    미답변 질문 목록 조회 API
    
    Query Parameters:
        department: 특정 부서만 조회 (생략 시 전체)
    
    Returns:
        JSON: {
            "success": true,
            "total": 전체 로그 수,
            "unanswered_count": 미답변 질문 수,
            "questions": [...] 질문 리스트
        }
    """
    try:
        department = request.args.get('department', '')
        
        if chatbot_manager and chatbot_manager.get_departments():
            all_questions = []
            total_unanswered = 0
            
            # 조회할 부서 목록
            departments = [department] if department else chatbot_manager.get_departments()
            
            for dept in departments:
                if dept not in chatbot_manager.chatbots:
                    continue
                    
                chatbot = chatbot_manager.chatbots[dept]
                if chatbot.enable_logging:
                    # 임시 파일 병합
                    chatbot.question_logger.merge_temp_file()
                    
                    # 질문 조회
                    df = chatbot.question_logger.get_all_questions()
                    questions = df.to_dict('records')
            
                    # 부서명 추가
                    for q in questions:
                        q['department'] = dept
                    
                    all_questions.extend(questions)
                    total_unanswered += chatbot.question_logger.get_unanswered_count()
            
            return jsonify({
                'success': True,
                'total': len(all_questions),
                'unanswered_count': total_unanswered,
                'questions': all_questions
            })
        else:
            return jsonify({
                'success': False,
                'error': '챗봇이 초기화되지 않았습니다.'
            })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })


@app.route('/logs')
def logs_page():
    """
    로그 조회 웹 페이지
    
    Returns:
        HTML: templates/logs.html 렌더링
    """
    return render_template('logs.html')


@app.route('/logo')
def serve_logo():
    """
    KTR 로고 이미지 제공
    
    Returns:
        Image: ktr로고.png 파일
    """
    return send_from_directory('.', 'ktr로고.png')


if __name__ == '__main__':
    # 1. 멀티 부서 챗봇 매니저 초기화
    initialize_chatbot()
    
    # 2. 서버 시작 안내 출력
    print("\n" + "="*60)
    print("Chat KTR 서버 시작 (멀티 부서 지원)")
    print("="*60)
    print(f"URL: http://localhost:8000")
    print(f"부서 수: {len(chatbot_manager.get_departments())}개")
    for dept_info in chatbot_manager.get_all_departments_info():
        print(f"  - {dept_info['name']}: {dept_info['qa_count']}개 Q&A")
    print("="*60 + "\n")
    
    # 3. Flask 웹 서버 실행
    app.run(host='0.0.0.0', port=8000, debug=False)

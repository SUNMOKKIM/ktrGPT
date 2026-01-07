"""
RAG (Retrieval-Augmented Generation) 기반 챗봇 v2
의미 기반 검색 (Semantic Search) 사용 - 로컬 임베딩 모델

핵심 개념:
    1. RAG: 학습 대신 검색 후 원본 답변 반환
    2. Embedding: 텍스트를 768차원 숫자 벡터로 변환 (로컬 모델)
    3. Cosine Similarity: 벡터 간 유사도 계산 (의미 비교)
    4. Threshold: 0.4 이상이면 관련 있다고 판단

작동 원리:
    1. 초기화: 엑셀 데이터 → 로컬 임베딩 생성 → 메모리 저장
    2. 질문: 사용자 질문 → 로컬 임베딩 생성
    3. 검색: 코사인 유사도로 가장 비슷한 질문 찾기
    4. 반환: 엑셀의 답변 그대로 반환 (ChatGPT 사용 안 함!)

장점:
    - 데이터 27개로 충분 (파인튜닝은 수백 개 필요)
    - 정확한 답변 (엑셀 데이터 그대로)
    - 초고속 응답 (~0.05초, 기존 대비 7배 빠름!)
    - 쉬운 업데이트 (엑셀만 수정)
    - API 비용 0원 (로컬 모델 사용)
    - 오프라인 동작 가능
    - 한국어 특화 모델로 더 정확함
"""
import os
import pandas as pd
import numpy as np
from typing import List, Tuple
import logging
import pickle
import json
from datetime import datetime
from sentence_transformers import SentenceTransformer
from config import EMBEDDING_CONFIG
from question_logger import QuestionLogger
from embedding_model_singleton import EmbeddingModelSingleton

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SemanticRAGChatbot:
    """의미 기반 검색을 사용하는 RAG 챗봇"""
    
    def __init__(self, excel_path: str, enable_logging: bool = True, log_path: str = None):
        """
        RAG 챗봇 초기화
        
        Args:
            excel_path: 질문-답변 데이터가 있는 엑셀 파일 경로
            enable_logging: 알 수 없는 질문 로깅 활성화 여부 (기본값: True)
            log_path: 미답변 질문 로그 파일 경로 (기본값: excel_path와 같은 폴더)
        
        Process:
            1. 로컬 임베딩 모델 로딩 (한국어 특화)
            2. 질문 로거 초기화 (enable_logging=True인 경우)
            3. 엑셀 파일에서 질문-답변 로딩
            4. 각 질문마다 임베딩 생성 (로컬 모델 사용)
            5. 임베딩을 메모리에 저장 (캐싱)
        
        Note:
            - 초기화 시 약 2-3초 소요 (모델 로딩 + 27개 임베딩 생성)
            - 한 번만 생성하고 재사용하므로 이후 검색은 빠름 (~0.05초)
            - OpenAI API 비용 없음, 오프라인 동작 가능
        """
        # 로컬 임베딩 모델 초기화 (싱글톤 사용 - 한 번만 로드)
        model_singleton = EmbeddingModelSingleton()
        self.embedding_model = model_singleton.get_model()
        logger.info("임베딩 모델 가져오기 완료 (싱글톤 공유)")
        
        # 지식 베이스 저장소 (질문, 답변) 튜플 리스트
        self.knowledge_base = []
        
        # 임베딩 저장소 (768차원 벡터 리스트)
        self.embeddings = []
        
        # 특수 질문 (질문 리스트 요청 질문들) - 임베딩 기반 유사도 비교용
        self.special_questions = [
            "어떤 질문에 대해서 답변 가능해?",
            "어떤 질문에 대답 가능해?",
            "무슨 질문 대답 가능해?",
            "무슨 질문에 대답 가능해?",
            "답변 가능한 질문은?",
            "대답 가능한 질문은?",
            "질문 리스트 알려줘",
            "질문 목록 알려줘"
        ]
        
        # 특수 질문들의 임베딩 (초기화 시 생성, 캐시)
        self.special_embeddings = None
        
        # 엑셀 파일 경로 (캐시 유효성 검증용)
        self.excel_path = excel_path
        
        # 캐시 파일 경로
        cache_dir = os.path.dirname(excel_path)
        self.cache_path = os.path.join(cache_dir, '.embeddings_cache.pkl')
        self.cache_meta_path = os.path.join(cache_dir, '.embeddings_cache_meta.json')
        
        # 질문 로거 초기화 (미답변 질문 자동 기록)
        # 로그 경로가 지정되지 않으면 엑셀 파일과 같은 폴더에 저장
        self.enable_logging = enable_logging
        if enable_logging:
            if log_path is None:
                # 엑셀 파일과 같은 폴더에 unanswered_questions.xlsx 생성
                excel_dir = os.path.dirname(excel_path)
                log_path = os.path.join(excel_dir, 'unanswered_questions.xlsx')
            self.question_logger = QuestionLogger(log_file=log_path)
            logger.info(f"질문 로거 활성화: {log_path}")
        
        # 지식 베이스 로딩 (엑셀 → 메모리)
        self._load_knowledge_base(excel_path)
        
        # 임베딩 생성 (텍스트 → 숫자 벡터)
        # 로컬 모델 사용으로 빠르게 처리
        self._generate_embeddings()
        
        # 특수 질문들의 임베딩 생성 (질문 리스트 요청 감지용)
        self._generate_special_embeddings()
        
        logger.info(f"지식 베이스 로딩 완료: {len(self.knowledge_base)}개 항목")
    
    def _load_knowledge_base(self, excel_path: str):
        """
        엑셀 파일에서 지식 베이스 로딩
        
        Args:
            excel_path: 엑셀 파일 경로 (data/data.xlsx)
        
        Process:
            1. Pandas로 엑셀 파일 읽기
            2. '질문', '답변' 컬럼 추출
            3. self.knowledge_base에 튜플로 저장
        
        Raises:
            Exception: 파일 없음 또는 컬럼 없음
        """
        try:
            # 엑셀 파일 읽기
            df = pd.read_excel(excel_path)
            
            # 질문-답변 쌍 추출 및 저장
            for _, row in df.iterrows():
                question = str(row['질문']).strip()  # 앞뒤 공백 제거
                answer = str(row['답변']).strip()
                self.knowledge_base.append((question, answer))
            
        except Exception as e:
            logger.error(f"지식 베이스 로딩 실패: {str(e)}")
            raise
    
    def _is_cache_valid(self) -> bool:
        """
        캐시가 유효한지 확인 (엑셀 파일이 수정되지 않았는지)
        
        Returns:
            bool: 캐시가 유효하면 True, 아니면 False
        """
        # 캐시 파일이 없으면 유효하지 않음
        if not os.path.exists(self.cache_path) or not os.path.exists(self.cache_meta_path):
            return False
        
        try:
            # 엑셀 파일 수정 시간
            excel_mtime = os.path.getmtime(self.excel_path)
            
            # 캐시 메타데이터 읽기
            with open(self.cache_meta_path, 'r', encoding='utf-8') as f:
                cache_meta = json.load(f)
            
            # 엑셀 파일 수정 시간 비교
            cached_excel_mtime = cache_meta.get('excel_mtime', 0)
            
            # 엑셀 파일이 수정되지 않았으면 캐시 유효
            if excel_mtime == cached_excel_mtime:
                return True
            
            logger.info(f"엑셀 파일이 수정되었습니다. 캐시 무효화: {self.excel_path}")
            return False
            
        except Exception as e:
            logger.warning(f"캐시 유효성 확인 실패: {str(e)}")
            return False
    
    def _load_embeddings_cache(self) -> bool:
        """
        캐시에서 임베딩 로드
        
        Returns:
            bool: 로드 성공하면 True, 실패하면 False
        """
        try:
            logger.info(f"캐시에서 임베딩 로드 중: {self.cache_path}")
            
            with open(self.cache_path, 'rb') as f:
                self.embeddings = pickle.load(f)
            
            logger.info(f"캐시에서 임베딩 로드 완료: {len(self.embeddings)}개")
            return True
            
        except Exception as e:
            logger.warning(f"캐시 로드 실패: {str(e)}")
            return False
    
    def _save_embeddings_cache(self):
        """
        임베딩을 캐시 파일로 저장
        """
        try:
            logger.info(f"임베딩 캐시 저장 중: {self.cache_path}")
            
            # 임베딩 저장
            with open(self.cache_path, 'wb') as f:
                pickle.dump(self.embeddings, f)
            
            # 메타데이터 저장 (엑셀 파일 수정 시간 포함)
            excel_mtime = os.path.getmtime(self.excel_path)
            cache_meta = {
                'excel_path': self.excel_path,
                'excel_mtime': excel_mtime,
                'embedding_count': len(self.embeddings),
                'created_at': datetime.now().isoformat()
            }
            
            with open(self.cache_meta_path, 'w', encoding='utf-8') as f:
                json.dump(cache_meta, f, indent=2, ensure_ascii=False)
            
            logger.info(f"임베딩 캐시 저장 완료")
            
        except Exception as e:
            logger.error(f"캐시 저장 실패: {str(e)}")
    
    def _generate_embeddings(self):
        """
        모든 질문에 대한 임베딩 생성 또는 캐시에서 로드
        
        Process:
            1. 캐시 유효성 확인 (엑셀 파일 수정 시간 체크)
            2-A. 캐시 유효 → 캐시에서 로드 (빠름!)
            2-B. 캐시 무효 → 새로 생성 후 캐시 저장
        
        Note:
            - 캐시가 있으면 즉시 로드 (약 0.1초)
            - 캐시가 없거나 엑셀이 수정되었으면 생성 (약 1-2초)
            
        Example:
            "MIS 설치" → [0.234, 0.567, ..., 0.891] (768개 숫자)
        """
        # 캐시 유효성 확인
        if self._is_cache_valid():
            # 캐시에서 로드
            if self._load_embeddings_cache():
                logger.info("캐시에서 임베딩 로드 완료 (빠름!)")
                return
        
        # 캐시가 없거나 무효하면 새로 생성
        logger.info("임베딩 생성 중... (캐시 없음 또는 엑셀 수정됨)")
        
        try:
            # 모든 질문 정규화
            normalized_questions = [
                self._normalize_text(question) 
                for question, _ in self.knowledge_base
            ]
            
            # 로컬 모델로 배치 임베딩 생성 (빠름!)
            # normalize_embeddings=True: 코사인 유사도 최적화
            embeddings = self.embedding_model.encode(
                normalized_questions,
                convert_to_numpy=True,
                normalize_embeddings=EMBEDDING_CONFIG['normalize_embeddings'],
                batch_size=EMBEDDING_CONFIG['batch_size'],
                show_progress_bar=True
            )
            
            # 리스트로 변환하여 저장
            self.embeddings = embeddings.tolist()
            
            logger.info(f"임베딩 생성 완료: {len(self.embeddings)}개 (차원: {len(self.embeddings[0])})")
            
            # 캐시에 저장
            self._save_embeddings_cache()
            
        except Exception as e:
            logger.error(f"임베딩 생성 실패: {str(e)}")
            # 실패 시 빈 벡터로 초기화
            dim = EMBEDDING_CONFIG['embedding_dim']
            self.embeddings = [[0] * dim for _ in self.knowledge_base]
    
    def _generate_special_embeddings(self):
        """
        특수 질문들(질문 리스트 요청)의 임베딩 생성 및 저장
        
        특수 질문 예시:
            - "어떤 질문에 대해서 답변 가능해?"
            - "무슨 질문 대답 가능해?"
            - "질문 리스트 알려줘"
        
        이 임베딩들은 사용자 질문과의 유사도를 비교하여
        질문 리스트 요청인지 판단하는 데 사용됩니다.
        """
        try:
            # 특수 질문들을 정규화
            normalized_special_questions = [
                self._normalize_text(q) for q in self.special_questions
            ]
            
            # 임베딩 생성
            special_embeddings = self.embedding_model.encode(
                normalized_special_questions,
                convert_to_numpy=True,
                normalize_embeddings=EMBEDDING_CONFIG['normalize_embeddings']
            )
            
            # 리스트로 변환하여 저장
            self.special_embeddings = special_embeddings.tolist()
            
            logger.info(f"특수 질문 임베딩 생성 완료: {len(self.special_questions)}개")
            
        except Exception as e:
            logger.error(f"특수 질문 임베딩 생성 실패: {str(e)}")
            self.special_embeddings = None
    
    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """
        코사인 유사도 계산 (두 벡터가 얼마나 비슷한지 측정)
        
        Args:
            vec1: 첫 번째 벡터 (1536차원)
            vec2: 두 번째 벡터 (1536차원)
        
        Returns:
            float: 유사도 (0 ~ 1 사이 값, 1에 가까울수록 유사)
        
        수학 공식:
            similarity = (A · B) / (||A|| × ||B||)
            - A · B: 내적 (dot product)
            - ||A||: 벡터 A의 크기 (norm)
            
        Example:
            vec1 = [0.5, 0.8, 0.3]
            vec2 = [0.6, 0.7, 0.4]
            → similarity = 0.95 (매우 유사!)
        """
        # NumPy 배열로 변환 (빠른 계산을 위해)
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)
        
        # 내적 계산
        dot_product = np.dot(vec1, vec2)
        
        # 각 벡터의 크기 계산
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)
        
        # 0으로 나누기 방지
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        # 코사인 유사도 = 내적 / (크기1 × 크기2)
        return dot_product / (norm1 * norm2)
    
    def _normalize_text(self, text: str) -> str:
        """
        텍스트 정규화 (대소문자 통일)
        
        목적:
            "MIS", "mis", "Mis" 등 다양한 표기를 같게 처리
        
        Args:
            text: 원본 텍스트
        
        Returns:
            정규화된 텍스트 (약어는 대문자로 통일)
        
        Example:
            "mis 설치해줘" → "MIS 설치해줘"
            "erp 복구" → "ERP 복구"
            
        Why:
            대소문자가 다르면 임베딩이 달라져서 검색이 안 될 수 있음
            정규화하면 "MIS" = "mis" 동일한 검색 결과!
        """
        normalized = text
        
        # 일반적인 약어 목록
        common_acronyms = ['MIS', 'ERP', 'EIIS', 'Q&A', 'KTR', 'NAC', 'SSO', 'GW', 'WM']
        
        # 각 약어를 대문자로 통일
        for acronym in common_acronyms:
            # mis → MIS, Mis → MIS, MIS → MIS
            normalized = normalized.replace(acronym.lower(), acronym)
            normalized = normalized.replace(acronym.upper(), acronym)
            normalized = normalized.replace(acronym.title(), acronym)
        
        return normalized
    
    def _find_similar_qa(self, query: str, top_k: int = 5, threshold: float = 0.6) -> List[Tuple[str, str, float]]:
        """
        의미 기반 유사 질문-답변 검색 (핵심 기능!)
        
        Args:
            query: 사용자 질문 (예: "mis 설치 방법")
            top_k: 반환할 상위 결과 개수 (기본값: 5개)
            threshold: 최소 유사도 임계값 (기본값: 0.6 = 60%)
        
        Returns:
            List[Tuple[질문, 답변, 유사도]]: 유사한 질문-답변 쌍 리스트
            예: [("MIS 설치해주세요", "MIS 설치 방법...", 0.941), ...]
        
        Process:
            1. 사용자 질문 정규화 ("mis" → "MIS")
            2. 질문 임베딩 생성 (로컬 모델 사용)
            3. 저장된 모든 질문 임베딩과 유사도 계산
            4. 유사도 높은 순으로 정렬
            5. 임계값 이상인 상위 k개만 반환
        
        Example:
            query = "mis 설치해줘"
            → normalized = "MIS 설치해줘"
            → embedding = [0.234, 0.567, ...] (768차원)
            → 유사도 계산:
                "MIS 설치해주세요": 0.941 ✅ (매우 유사)
                "EIIS 설치해주세요": 0.632 ✅
                "전화": 0.123 ❌ (임계값 0.6 미만)
            → 반환: [("MIS 설치해주세요", "...", 0.941), ...]
        """
        try:
            # 1. 쿼리 정규화 (대소문자 통일)
            # "mis" → "MIS", "erp" → "ERP"
            normalized_query = self._normalize_text(query)
            
            # 2. 쿼리 임베딩 생성 (로컬 모델 사용)
            # 텍스트 → 768차원 벡터
            query_embedding = self.embedding_model.encode(
                normalized_query,
                convert_to_numpy=True,
                normalize_embeddings=EMBEDDING_CONFIG['normalize_embeddings']
            )
            
            # 3. 저장된 모든 질문과 유사도 계산
            similarities = []
            for i, (q, a) in enumerate(self.knowledge_base):
                # 코사인 유사도 계산 (0 ~ 1 사이 값)
                similarity = self._cosine_similarity(query_embedding, self.embeddings[i])
                similarities.append((similarity, q, a))
            
            # 4. 유사도 높은 순으로 정렬 (내림차순)
            similarities.sort(reverse=True, key=lambda x: x[0])
            
            # 5. 임계값 이상인 상위 k개만 반환
            # 예: threshold=0.4 → 40% 이상 유사한 것만
            results = [(q, a, sim) for sim, q, a in similarities[:top_k] if sim >= threshold]
            
            return results
            
        except Exception as e:
            logger.error(f"검색 실패: {str(e)}")
            return []
    
    def check_and_reload_if_updated(self):
        """
        엑셀 파일이 수정되었는지 확인하고, 수정되었으면 자동으로 재생성
        
        Process:
            1. 엑셀 파일 수정 시간 체크
            2. 캐시와 비교하여 수정되었는지 확인
            3. 수정되었으면 지식 베이스와 임베딩 재생성
        """
        if not self._is_cache_valid():
            logger.info(f"엑셀 파일이 수정되었습니다. 자동 재생성 중: {self.excel_path}")
            # 지식 베이스 재로딩
            self.knowledge_base.clear()
            self._load_knowledge_base(self.excel_path)
            # 임베딩 재생성 (캐시 무효화되어 새로 생성됨)
            self._generate_embeddings()
            logger.info(f"자동 재생성 완료: {len(self.knowledge_base)}개 항목")
    
    def generate_answer(self, question: str) -> str:
        """
        질문에 대한 답변 생성 (메인 함수!)
        
        Args:
            question: 사용자 질문 (예: "mis 설치해줘")
        
        Returns:
            str: 답변 텍스트 (엑셀 데이터 그대로)
        
        Process Flow:
            1. 엑셀 파일 수정 체크 (자동 재생성)
            2. 유사한 질문 검색
               ↓
            3-A. 찾음 → 답변 반환
            3-B. 못 찾음 → 로그에 기록 + "찾을 수 없습니다" 반환
        
        Example:
            질문: "mis 설치해줘"
            → 검색: "MIS 설치해주세요" 찾음 (유사도 0.941)
            → 답변: "MIS 설치 - 그룹웨어 게시판 > ..."
        
        Note:
            - ChatGPT 사용 안 함! (엑셀 답변 그대로)
            - 유사도 0.6 이상: 답변 반환
            - 유사도 0.6 미만: "질문 없다"고 답변
            - 엑셀 파일 수정 시 자동으로 재생성됨
        """
        # 엑셀 파일 수정 체크 및 자동 재생성
        self.check_and_reload_if_updated()
        
        logger.info(f"질문 처리 중: {question}")
        
        # 1. 특수 질문(질문 리스트 요청)인지 임베딩 기반 유사도로 확인
        if self.special_embeddings is not None:
            question_normalized = self._normalize_text(question)
            query_embedding = self.embedding_model.encode(
                question_normalized,
                convert_to_numpy=True,
                normalize_embeddings=EMBEDDING_CONFIG['normalize_embeddings']
            )
            
            # 특수 질문들과의 유사도 계산
            max_special_similarity = 0.0
            for special_embedding in self.special_embeddings:
                similarity = self._cosine_similarity(query_embedding, special_embedding)
                max_special_similarity = max(max_special_similarity, similarity)
            
            # 특수 질문과의 유사도가 0.85 이상이면 질문 리스트 반환
            if max_special_similarity >= 0.85:
                logger.info(f"특수 질문 감지 (유사도: {max_special_similarity:.3f}), 질문 리스트 반환")
                return self._get_all_questions_list()
        
        # 2. 유사한 질문-답변 검색 (의미 기반)
        # top_k=5: 상위 5개, threshold=0.6: 60% 이상 유사
        similar_qas = self._find_similar_qa(question, top_k=5, threshold=0.6)
        
        # 3-A. 검색 결과 없음 (유사도 모두 0.8 미만)
        if not similar_qas:
            # 알 수 없는 질문 로깅 (자동으로 엑셀에 기록)
            if self.enable_logging:
                self.question_logger.log_unknown_question(question)
                logger.info(f"알 수 없는 질문 로그에 추가: {question}")
            
            return """😅 죄송합니다!

해당 질문에 대한 정보를 찾을 수 없습니다.

💡 이렇게 해보세요:
  • 다른 키워드로 질문해 보세요
  • "어떤 질문에 대답 가능해?" 라고 물어보세요
  • 관리자에게 문의해 주세요

📝 이 질문은 자동으로 기록되었습니다."""
        
        # 3-B. 검색 성공 - 가장 유사한 답변 선택
        best_q, best_a, best_sim = similar_qas[0]  # 첫 번째가 가장 유사
        logger.info(f"가장 유사한 질문: '{best_q}' (유사도: {best_sim:.3f})")
        
        # 3. 답변 형식 구성 (항상 매칭된 질문 표시)
        # 유사도 퍼센트 계산
        similarity_percent = int(best_sim * 100)
        
        result = f"📌 \"{best_q}\"\n\n{best_a}"
        
        # 4. 추가 관련 정보가 있으면 제공
        # 2~5위 중 유사도 0.6 이상인 질문들만 표시
        if len(similar_qas) > 1:
            related_items = [q for q, a, sim in similar_qas[1:] if sim >= 0.6]
            if related_items:
                result += "\n\n───────────────────\n📎 관련 질문:\n"
                result += "\n".join([f"  • {q}" for q in related_items])
        
        return result
    
    def get_all_questions(self) -> List[str]:
        """
        모든 질문 리스트를 반환 (API용)
        
        Returns:
            List[str]: 모든 질문 리스트
        """
        if not self.knowledge_base:
            return []
        
        return [q for q, _ in self.knowledge_base]
    
    def _get_all_questions_list(self) -> str:
        """
        모든 질문 리스트 반환 (어떤 질문에 대답 가능해? 질문용)
        
        Process:
            1. 엑셀 파일 수정 여부 확인 및 재로딩
            2. 엑셀 파일에서 직접 최신 질문 리스트 읽기 (항상 최신 데이터 보장)
        
        Returns:
            str: 모든 질문 리스트를 포맷팅한 문자열
        """
        # 엑셀 파일이 수정되었는지 확인하고 재로딩 (최신 데이터 보장)
        self.check_and_reload_if_updated()
        
        # 엑셀 파일에서 직접 최신 질문 리스트 읽기 (캐시 무관, 항상 최신)
        try:
            import pandas as pd
            df = pd.read_excel(self.excel_path)
            # 엑셀 파일에서 직접 질문 추출 (최신 데이터 보장)
            questions = [str(row['질문']).strip() for _, row in df.iterrows() if str(row['질문']).strip()]
        except Exception as e:
            logger.warning(f"엑셀 파일 직접 읽기 실패, knowledge_base 사용: {str(e)}")
            # 엑셀 읽기 실패 시 knowledge_base 사용
            if not self.knowledge_base:
                return "등록된 질문이 없습니다."
            questions = [q for q, _ in self.knowledge_base]
        
        if not questions:
            return "등록된 질문이 없습니다."
        
        result = f"📋 답변 가능한 질문 목록 (총 {len(questions)}개):\n\n"
        
        for i, question in enumerate(questions, 1):
            result += f"{i}. {question}\n"
        
        result += "\n💡 위 질문들 중 하나를 선택해서 질문해주세요!"
        
        return result
    
    def interactive_mode(self):
        """대화형 모드"""
        print("\n=== 의미 기반 검색 RAG 챗봇 ===")
        print("질문을 입력하세요 (종료하려면 'quit' 입력)")
        print(f"지식 베이스: {len(self.knowledge_base)}개 질문-답변")
        print("✨ 의미 기반 검색으로 비슷한 질문도 찾습니다!")
        
        while True:
            question = input("\n질문: ").strip()
            
            if question.lower() in ['quit', 'exit', '종료']:
                print("챗봇을 종료합니다.")
                break
            
            if not question:
                continue
            
            try:
                answer = self.generate_answer(question)
                print(f"\n답변: {answer}")
            except Exception as e:
                print(f"오류 발생: {str(e)}")


def main():
    """메인 실행 함수"""
    import argparse
    
    parser = argparse.ArgumentParser(description='의미 기반 RAG 챗봇')
    parser.add_argument('--excel_path', type=str, default='./data/data.xlsx',
                       help='질문-답변 엑셀 파일 경로')
    
    args = parser.parse_args()
    
    try:
        # RAG 챗봇 초기화
        print("챗봇 초기화 중... (임베딩 생성)")
        chatbot = SemanticRAGChatbot(args.excel_path)
        
        # 대화형 모드 시작
        chatbot.interactive_mode()
        
    except Exception as e:
        logger.error(f"챗봇 실행 실패: {str(e)}")
        print(f"오류: {str(e)}")


if __name__ == "__main__":
    main()

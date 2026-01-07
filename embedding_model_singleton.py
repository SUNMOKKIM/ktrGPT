"""
임베딩 모델 싱글톤 패턴 구현

목적:
    모든 부서 챗봇이 하나의 임베딩 모델 인스턴스를 공유하여
    메모리 사용량을 최소화하고 초기화 시간을 단축

작동 방식:
    1. 첫 번째 챗봇 초기화 시 모델 로드
    2. 이후 챗봇들은 동일한 모델 인스턴스 재사용
    3. 메모리 절약: 모델 1개만 메모리에 상주

특수 처리:
    - Docker 환경에서 발생하는 "meta tensor" 오류 방지
    - device_map=None 설정으로 명시적 디바이스 할당
"""
from sentence_transformers import SentenceTransformer
from config import EMBEDDING_CONFIG
import logging
import os
import torch

logger = logging.getLogger(__name__)

class EmbeddingModelSingleton:
    """임베딩 모델 싱글톤 클래스"""
    _instance = None
    _model = None
    _patched = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(EmbeddingModelSingleton, cls).__new__(cls)
        return cls._instance
    
    @classmethod
    def _patch_transformers(cls):
        """
        transformers 라이브러리 패치 적용
        
        목적:
            Docker 환경에서 발생하는 "Cannot copy out of meta tensor" 오류 방지
        
        처리 내용:
            - device_map을 명시적으로 None으로 설정
            - low_cpu_mem_usage를 False로 설정
            - 메타 텐서 대신 실제 텐서로 모델 로드
        
        Note:
            - 한 번만 패치 적용 (클래스 변수로 관리)
            - 모든 챗봇에서 동일한 패치 공유
        """
        if cls._patched:
            return
        
        import transformers
        if not hasattr(cls, '_original_from_pretrained'):
            # 원본 함수 백업
            cls._original_from_pretrained = transformers.AutoModel.from_pretrained
            cls._original_tokenizer_from_pretrained = transformers.AutoTokenizer.from_pretrained
            
            def patched_model_from_pretrained(*args, **kwargs):
                """패치된 모델 로드 함수"""
                # device_map을 명시적으로 None으로 설정하여 메타 텐서 사용 방지
                if 'device_map' not in kwargs:
                    kwargs['device_map'] = None
                kwargs['low_cpu_mem_usage'] = False
                return cls._original_from_pretrained(*args, **kwargs)
            
            def patched_tokenizer_from_pretrained(*args, **kwargs):
                """패치된 토크나이저 로드 함수"""
                # tokenizer는 device_map이 필요 없지만 일관성을 위해 유지
                return cls._original_tokenizer_from_pretrained(*args, **kwargs)
            
            # 패치 적용
            transformers.AutoModel.from_pretrained = patched_model_from_pretrained
            transformers.AutoTokenizer.from_pretrained = patched_tokenizer_from_pretrained
            cls._patched = True
            logger.info("transformers 패치 적용 완료 (device_map 비활성화)")
    
    def get_model(self):
        """
        임베딩 모델 인스턴스 반환 (싱글톤 패턴)
        
        Returns:
            SentenceTransformer: 임베딩 모델 인스턴스
        
        Process:
            1. 첫 호출 시: 모델 로드 (약 2-3초 소요)
            2. 이후 호출: 기존 인스턴스 반환 (즉시)
        
        Note:
            - 모든 부서 챗봇이 동일한 모델 인스턴스 공유
            - 메모리 효율적: 모델 1개만 메모리에 상주
        """
        if self._model is None:
            logger.info(f"임베딩 모델 로딩 중: {EMBEDDING_CONFIG['model_name']}")
            
            # 메타 텐서 오류 방지를 위한 환경 변수 설정
            os.environ['TRANSFORMERS_NO_ADVISORY_WARNINGS'] = '1'
            os.environ['HF_HUB_DISABLE_EXPERIMENTAL_WARNING'] = '1'
            
            # transformers의 device_map 사용 비활성화 패치 적용
            self._patch_transformers()
            
            try:
                # SentenceTransformer 로드
                self._model = SentenceTransformer(
                    EMBEDDING_CONFIG['model_name'],
                    device=EMBEDDING_CONFIG['device']
                )
                
                logger.info(f"임베딩 모델 로딩 완료 (싱글톤, 디바이스: {EMBEDDING_CONFIG['device']})")
            except Exception as e:
                logger.error(f"모델 로딩 중 오류 발생: {str(e)}")
                import traceback
                logger.error(f"상세 오류:\n{traceback.format_exc()}")
                raise
        return self._model


"""
임베딩 모델 싱글톤
모든 챗봇이 하나의 임베딩 모델 인스턴스를 공유하도록 함
"""
from sentence_transformers import SentenceTransformer
from config import EMBEDDING_CONFIG
import logging

logger = logging.getLogger(__name__)

class EmbeddingModelSingleton:
    """임베딩 모델 싱글톤 클래스"""
    _instance = None
    _model = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(EmbeddingModelSingleton, cls).__new__(cls)
        return cls._instance
    
    def get_model(self):
        """임베딩 모델 인스턴스 반환 (한 번만 로드)"""
        if self._model is None:
            logger.info(f"임베딩 모델 로딩 중: {EMBEDDING_CONFIG['model_name']}")
            self._model = SentenceTransformer(
                EMBEDDING_CONFIG['model_name'],
                device=EMBEDDING_CONFIG['device']
            )
            logger.info("임베딩 모델 로딩 완료 (싱글톤)")
        return self._model


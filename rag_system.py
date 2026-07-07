from config import Config
from models import ModelFactory
from document_processor import DocumentProcessor
from vector_store_manager import VectorStoreManager
from rag_chain import RagChainService


class RagSystem:
    def __init__(self, pdf_path=None, persist_directory=None):
        self.config = Config()

        self.pdf_path = pdf_path or self.config.default_pdf_path
        self.persist_directory = persist_directory or self.config.persist_directory

        self.model_factory = ModelFactory(self.config)
        self.embeddings = self.model_factory.create_embeddings()
        self.llm = self.model_factory.create_llm()

        self.vector_store = None
        self.rag_service = None

    def start(self):
        document_processor = DocumentProcessor(
            pdf_path=self.pdf_path,
            embeddings=self.embeddings,
            config=self.config
        )

        vector_store_manager = VectorStoreManager(
            persist_directory=self.persist_directory,
            embeddings=self.embeddings,
            config=self.config
        )

        self.vector_store = vector_store_manager.load_or_create(
            chunks_loader_callback=document_processor.load_and_split
        )

        self.rag_service = RagChainService(
            vector_store=self.vector_store,
            llm=self.llm,
            config=self.config
        )
        self.rag_service.build()

    def ask(self, question):
        if self.rag_service is None:
            return "Hata: Sistem henüz başlatılmadı!"
        return self.rag_service.ask(question)
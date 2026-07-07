import os
from dotenv import load_dotenv


class Config:
    def __init__(self):
        load_dotenv()

        self.google_api_key = os.getenv("GOOGLE_API_KEY")
        if not self.google_api_key:
            raise ValueError("GOOGLE_API_KEY bulunamadı! .env dosyanı kontrol et.")

        self.embedding_model = "models/gemini-embedding-2-preview"
        self.llm_model = "models/gemini-2.5-pro"
        self.temperature = 0

        self.persist_directory = "./kurtulus_savasi_db"
        self.default_pdf_path = "kurtulus_savasi.pdf"

        self.chunk_threshold_type = "gradient"
        self.chunk_threshold_amount = 0.8

        self.retriever_search_type = "mmr"
        self.retriever_k = 10
        self.retriever_fetch_k = 20

        self.batch_size = 100
        self.batch_sleep_seconds = 1
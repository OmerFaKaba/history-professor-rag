import os
import time
from langchain_chroma import Chroma


class VectorStoreManager:
    def __init__(self, persist_directory, embeddings, config):
        self.persist_directory = persist_directory
        self.embeddings = embeddings
        self.config = config

    def load_or_create(self, chunks_loader_callback=None):
        """
        Eğer DB varsa yükler.
        Yoksa chunks_loader_callback ile chunk'ları üretip DB oluşturur.
        """
        if os.path.exists(self.persist_directory):
            print(f"--- Mevcut veritabanı bulundu: {self.persist_directory} yükleniyor ---")
            return Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )

        print("--- Veritabanı bulunamadı. PDF işleniyor (bu biraz sürebilir)... ---")

        if chunks_loader_callback is None:
            raise ValueError("DB yoksa chunks_loader_callback verilmelidir.")

        chunks = chunks_loader_callback()

        vector_store = Chroma(
            embedding_function=self.embeddings,
            persist_directory=self.persist_directory
        )

        batch_size = self.config.batch_size
        for i in range(0, len(chunks), batch_size):
            batch = chunks[i:i + batch_size]
            vector_store.add_documents(batch)
            print(f"İlerleme: {i + len(batch)} / {len(chunks)} parça kaydedildi...")
            time.sleep(self.config.batch_sleep_seconds)

        print("--- Veritabanı oluşturuldu ve kayıt tamamlandı ---")
        return vector_store
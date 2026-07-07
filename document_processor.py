from langchain_community.document_loaders import PyPDFLoader
from langchain_experimental.text_splitter import SemanticChunker


class DocumentProcessor:
    def __init__(self, pdf_path, embeddings, config):
        self.pdf_path = pdf_path
        self.embeddings = embeddings
        self.config = config

    def load_and_split(self):
        print("--- PDF yükleniyor ---")
        loader = PyPDFLoader(self.pdf_path)
        document = loader.load()

        print(f"--- PDF yüklendi. Toplam sayfa/parça: {len(document)} ---")
        print("--- Semantic chunking başlıyor ---")

        splitter = SemanticChunker(
            embeddings=self.embeddings,
            breakpoint_threshold_type=self.config.chunk_threshold_type,
            breakpoint_threshold_amount=self.config.chunk_threshold_amount
        )

        all_chunks = splitter.split_documents(document)
        clean_chunks = [chunk for chunk in all_chunks if chunk.page_content.strip()]

        print(f"PDF {len(all_chunks)} parçaya bölündü.")
        print(f"Boş chunk'lar temizlendi. Kalan chunk sayısı: {len(clean_chunks)}")

        return clean_chunks
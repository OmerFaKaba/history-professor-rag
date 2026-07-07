from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


class RagChainService:
    def __init__(self, vector_store, llm, config):
        self.vector_store = vector_store
        self.llm = llm
        self.config = config
        self.retriever = None
        self.chain = None

    def build(self):
        if self.vector_store is None:
            raise ValueError("Vector store oluşturulamadı!")

        self.retriever = self.vector_store.as_retriever(
            search_type=self.config.retriever_search_type,
            search_kwargs={
                "k": self.config.retriever_k,
                "fetch_k": self.config.retriever_fetch_k
            }
        )

        prompt = ChatPromptTemplate.from_template("""
Sen uzman bir tarih profesörüsün.
Sadece sana verilen context bilgilerini kullanarak cevap ver.
Eğer context içinde yeterli bilgi yoksa bunu açıkça söyle.

Context:
{context}

Question:
{question}
""")

        self.chain = (
            {"context": self.retriever, "question": RunnablePassthrough()}
            | prompt
            | self.llm
            | StrOutputParser()
        )

        print("--- RAG sistemi hazır ---")

    def ask(self, question):
        if self.chain is None or self.retriever is None:
            return "Hata: Sistem bileşenleri yüklenemedi!"

        try:
            print("\n--- Soru alındı ---")
            print(f"Soru: {question}")

            print("--- Retriever çalışıyor ---")
            docs = self.retriever.invoke(question)
            print(f"Bulunan chunk sayısı: {len(docs)}")

            print("--- LLM cevap üretiyor ---")
            answer = self.chain.invoke(question)
            print("--- LLM cevabı tamamladı ---")

            print("\n" + "=" * 20 + " CEVAP " + "=" * 20)
            print(answer)

            print("\n" + "=" * 20 + " KAYNAKLAR " + "=" * 20)
            if not docs:
                print("Kaynak chunk bulunamadı.")
            else:
                for i, doc in enumerate(docs):
                    page = doc.metadata.get("page", 0) + 1
                    text = doc.page_content[:200].replace("\n", " ")
                    print(f"[{i+1}] Sayfa: {page} | {text}...")
                    print("-" * 60)

            return answer

        except Exception as e:
            error_message = f"Hata oluştu: {str(e)}"
            print(error_message)
            return error_message
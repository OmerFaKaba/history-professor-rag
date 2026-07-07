from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI


class ModelFactory:
    def __init__(self, config):
        self.config = config

    def create_embeddings(self):
        return GoogleGenerativeAIEmbeddings(
            model=self.config.embedding_model
        )

    def create_llm(self):
        return ChatGoogleGenerativeAI(
            model=self.config.llm_model,
            temperature=self.config.temperature
        )
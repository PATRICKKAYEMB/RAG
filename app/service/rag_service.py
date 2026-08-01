from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.core.config import settings


class RagServices:

    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=settings.LLM_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0
        )

        self.embeddings = GoogleGenerativeAIEmbeddings(
            model=settings.EMBEDDING_MODEL,
            google_api_key=settings.GOOGLE_API_KEY
        )

        self.persistance_directory = "./chroma"
        
        # Chargement du vectorstore existant sur le disque
        self.vector_store = Chroma(
            persist_directory=self.persistance_directory,
            embedding_function=self.embeddings
        )
        
        self.retriever = self.vector_store.as_retriever(search_kwargs={"k": 3})
        self.rag_chain = None
        self.build_rag_chain()

    def build_rag_chain(self):
        prompt_template = """Tu es un assistant IA qui aide les utilisateurs à répondre à leurs questions en utilisant les documents fournis.
Si tu ne connais pas la réponse, réponds honnêtement que tu ne sais pas.

Contexte : {context}
Question : {question}

Réponse :"""

        # Utilisation de PromptTemplate.from_template pour une chaîne textuelle simple
        prompt = PromptTemplate.from_template(prompt_template)

        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)

        self.rag_chain = (
            {
                "context": (lambda x: x["question"]) | self.retriever | format_docs,
                "question": lambda x: x["question"]
            }
            | prompt
            | self.llm
            | StrOutputParser()
        )

    def ingest_document(self, file_path: str):
        if not file_path.endswith(".pdf"):
            return "Format de fichier non pris en charge."

        loader = PyPDFLoader(file_path)
        docs = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(docs)

        # Ajout des nouveaux documents à la base vectorielle
        self.vector_store = Chroma.from_documents(
            persist_directory=self.persistance_directory,
            documents=chunks,
            embedding=self.embeddings
        )

        self.retriever = self.vector_store.as_retriever(search_kwargs={"k": 3})
        self.build_rag_chain()

    def question(self, question: str):
        if not question:
            return "Veuillez entrer une question."
        
        if not self.rag_chain:
            return "Aucun document sélectionné."
            
        return self.rag_chain.invoke({"question": question})

rag_services = RagServices()
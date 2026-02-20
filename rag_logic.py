from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

class RAGBackend:
    def __init__(self, model_name="llama3.2", embedding_model="nomic-embed-text"):
        self.model_name = model_name
        self.embedding_model = embedding_model
        self.embeddings = OllamaEmbeddings(model=self.embedding_model)
        self.llm = ChatOllama(model=self.model_name)
        self.vector_store = None
        self.retriever = None

    def process_document(self, file_path):
        """Loads and processes a document into the vector store."""
        if file_path.endswith('.pdf'):
            loader = PyPDFLoader(file_path)
        else:
            loader = TextLoader(file_path)
            
        docs = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        splits = text_splitter.split_documents(docs)
        
        # Initialize or update vector store
        if self.vector_store is None:
            self.vector_store = Chroma.from_documents(
                documents=splits, 
                embedding=self.embeddings,
                persist_directory="./chroma_db"
            )
        else:
            self.vector_store.add_documents(splits)
            
        self.retriever = self.vector_store.as_retriever()
        return len(splits)

    def query(self, user_input):
        """Queries the RAG system."""
        if self.retriever is None:
            # Fallback to direct LLM if no docs uploaded
            response = self.llm.invoke(user_input)
            return response.content
            
        # Manual RAG Chain
        template = """Answer the question based only on the following context:
        {context}

        Question: {question}
        """
        prompt = ChatPromptTemplate.from_template(template)
        
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)

        rag_chain = (
            {"context": self.retriever | format_docs, "question": RunnablePassthrough()}
            | prompt
            | self.llm
            | StrOutputParser()
        )
        
        return rag_chain.invoke(user_input)


if __name__ == "__main__":
    # Quick test if needed
    backend = RAGBackend()
    print("Backend initialized.")

"""
Q&A Chatbot Module with RAG (Retrieval Augmented Generation)
"""
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
from utils.config import Config
import os

class QAChatbot:
    """Q&A Chatbot with RAG capabilities"""
    
    def __init__(self):
        Config.validate()
        self.llm = ChatOpenAI(
            model=Config.MODEL_NAME,
            temperature=0.3,
            openai_api_key=Config.OPENAI_API_KEY
        )
        self.embeddings = OpenAIEmbeddings(
            model=Config.EMBEDDING_MODEL,
            openai_api_key=Config.OPENAI_API_KEY
        )
        self.vector_store = None
        self.retriever = None
        self.chain = None
        self.chat_history = []
    
    def load_documents(self, documents):
        """
        Load and process documents for RAG
        
        Args:
            documents: List of Document objects from LangChain
        """
        if not documents:
            return False
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=Config.CHUNK_SIZE,
            chunk_overlap=Config.CHUNK_OVERLAP
        )
        
        chunks = text_splitter.split_documents(documents)
        
        # Create vector store
        self.vector_store = FAISS.from_documents(chunks, self.embeddings)
        self.retriever = self.vector_store.as_retriever(search_kwargs={"k": 3})
        
        # Create prompt template
        template = """You are a helpful assistant that answers questions based on the provided context.
        
Context from documents:
{context}

Question: {question}

Answer based on the context provided. If the answer is not in the context, say so."""
        
        prompt = ChatPromptTemplate.from_template(template)
        
        # Create chain using LCEL (LangChain Expression Language)
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)
        
        self.chain = (
            {
                "context": self.retriever | format_docs,
                "question": RunnablePassthrough()
            }
            | prompt
            | self.llm
            | StrOutputParser()
        )
        
        return True
    
    def ask(self, question):
        """
        Ask a question and get an answer
        
        Args:
            question: User's question
        
        Returns:
            Dictionary with answer and source documents
        """
        if not self.chain:
            return {
                "answer": "No documents loaded. Please upload documents first.",
                "sources": []
            }
        
        try:
            # Get answer
            answer = self.chain.invoke(question)
            
            # Get source documents
            docs = self.retriever.get_relevant_documents(question)
            sources = [doc.page_content[:200] + "..." for doc in docs]
            
            # Update chat history
            self.chat_history.append(HumanMessage(content=question))
            self.chat_history.append(AIMessage(content=answer))
            
            # Keep only last 10 messages to avoid token limit
            if len(self.chat_history) > 10:
                self.chat_history = self.chat_history[-10:]
            
            return {
                "answer": answer,
                "sources": sources
            }
        except Exception as e:
            return {
                "answer": f"Error processing question: {str(e)}",
                "sources": []
            }
    
    def clear_memory(self):
        """Clear conversation memory"""
        self.chat_history = []


"""
Embedding utilities for vector storage and similarity search
"""
import os
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.config import Config

def get_embeddings():
    """Get OpenAI embeddings instance"""
    Config.validate()
    return OpenAIEmbeddings(
        model=Config.EMBEDDING_MODEL,
        openai_api_key=Config.OPENAI_API_KEY
    )

def create_vector_store(documents):
    """
    Create a FAISS vector store from documents
    
    Args:
        documents: List of Document objects from LangChain
    
    Returns:
        FAISS vector store
    """
    embeddings = get_embeddings()
    
    # Split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=Config.CHUNK_SIZE,
        chunk_overlap=Config.CHUNK_OVERLAP
    )
    
    chunks = text_splitter.split_documents(documents)
    
    # Create vector store
    vector_store = FAISS.from_documents(chunks, embeddings)
    
    return vector_store

def load_vector_store(path):
    """
    Load a FAISS vector store from disk
    
    Args:
        path: Path to the vector store directory
    
    Returns:
        FAISS vector store or None if not found
    """
    if not os.path.exists(path):
        return None
    
    embeddings = get_embeddings()
    try:
        vector_store = FAISS.load_local(path, embeddings)
        return vector_store
    except Exception as e:
        print(f"Error loading vector store: {e}")
        return None

def save_vector_store(vector_store, path):
    """
    Save a FAISS vector store to disk
    
    Args:
        vector_store: FAISS vector store
        path: Path to save the vector store
    """
    os.makedirs(path, exist_ok=True)
    vector_store.save_local(path)


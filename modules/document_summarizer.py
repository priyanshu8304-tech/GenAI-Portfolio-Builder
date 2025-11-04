"""
Document Summarization Module
Supports PDF, Word documents, and text files
"""
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from utils.config import Config
import streamlit as st

class DocumentSummarizer:
    """Summarize documents using OpenAI"""
    
    def __init__(self):
        Config.validate()
        self.llm = ChatOpenAI(
            model=Config.MODEL_NAME,
            temperature=0.3,
            openai_api_key=Config.OPENAI_API_KEY
        )
    
    def summarize(self, text, summary_type="concise"):
        """
        Summarize text content
        
        Args:
            text: Text content to summarize
            summary_type: Type of summary ("concise", "detailed", "bullet_points")
        
        Returns:
            Summary string
        """
        if not text or len(text.strip()) < 50:
            return "Text is too short to summarize effectively."
        
        # Define prompts based on summary type
        prompts = {
            "concise": "Provide a concise 2-3 sentence summary of the following text:",
            "detailed": "Provide a detailed summary covering all key points of the following text:",
            "bullet_points": "Provide a summary in bullet points covering the main topics:"
        }
        
        system_prompt = prompts.get(summary_type, prompts["concise"])
        
        messages = [
            SystemMessage(content="You are an expert at summarizing documents. Provide clear, accurate summaries."),
            HumanMessage(content=f"{system_prompt}\n\n{text}")
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"Error generating summary: {str(e)}"
    
    def extract_key_points(self, text):
        """
        Extract key points from text
        
        Args:
            text: Text content
        
        Returns:
            List of key points
        """
        prompt = f"""Extract the key points from the following text. 
        Return them as a numbered list of the most important points:
        
        {text}
        """
        
        messages = [
            SystemMessage(content="You are an expert at extracting key information from documents."),
            HumanMessage(content=prompt)
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"Error extracting key points: {str(e)}"


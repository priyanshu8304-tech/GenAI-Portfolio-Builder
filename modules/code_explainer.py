"""
Code Explanation and Improvement Module
"""
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from utils.config import Config

class CodeExplainer:
    """Explain and improve code using OpenAI"""
    
    def __init__(self):
        Config.validate()
        self.llm = ChatOpenAI(
            model=Config.MODEL_NAME,
            temperature=0.2,
            openai_api_key=Config.OPENAI_API_KEY
        )
    
    def explain(self, code, language=None):
        """
        Explain what code does
        
        Args:
            code: Code string to explain
            language: Programming language (auto-detected if None)
        
        Returns:
            Explanation string
        """
        if not code or len(code.strip()) < 10:
            return "Code is too short to explain."
        
        prompt = f"""Explain the following code in detail. 
        Describe what it does, how it works, and what each significant part accomplishes.
        Be clear and educational:
        
        ```{language or ""}
        {code}
        ```
        """
        
        messages = [
            SystemMessage(content="You are an expert programmer and educator. Explain code clearly and thoroughly."),
            HumanMessage(content=prompt)
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"Error explaining code: {str(e)}"
    
    def improve(self, code, language=None):
        """
        Suggest improvements for code
        
        Args:
            code: Code string to improve
            language: Programming language
        
        Returns:
            Improved code with suggestions
        """
        prompt = f"""Review the following code and provide an improved version.
        Include:
        1. The improved code
        2. Brief explanations of the improvements made
        3. Best practices applied
        
        Original code:
        ```{language or ""}
        {code}
        ```
        """
        
        messages = [
            SystemMessage(content="You are an expert code reviewer. Provide improved code with best practices."),
            HumanMessage(content=prompt)
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"Error improving code: {str(e)}"
    
    def explain_and_improve(self, code, language=None):
        """
        Both explain and improve code
        
        Args:
            code: Code string
            language: Programming language
        
        Returns:
            Combined explanation and improvement
        """
        explanation = self.explain(code, language)
        improvement = self.improve(code, language)
        
        return f"## Code Explanation\n\n{explanation}\n\n## Code Improvements\n\n{improvement}"


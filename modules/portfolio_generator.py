"""
Portfolio Content Generation Module
Generates professional project descriptions, README files, and portfolio content
"""
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from utils.config import Config

class PortfolioGenerator:
    """Generate portfolio-ready content"""
    
    def __init__(self):
        Config.validate()
        self.llm = ChatOpenAI(
            model=Config.MODEL_NAME,
            temperature=0.7,
            openai_api_key=Config.OPENAI_API_KEY
        )
    
    def generate_project_description(self, project_name, description, tech_stack, features=None):
        """
        Generate a professional project description
        
        Args:
            project_name: Name of the project
            description: Brief description
            tech_stack: List of technologies used
            features: Optional list of features
        
        Returns:
            Professional project description
        """
        tech_stack_str = ", ".join(tech_stack) if isinstance(tech_stack, list) else tech_stack
        features_str = "\n".join([f"- {f}" for f in features]) if features else "Not specified"
        
        prompt = f"""Create a professional, engaging project description for a portfolio.
        
        Project Name: {project_name}
        Description: {description}
        Technologies: {tech_stack_str}
        Features:
        {features_str}
        
        Generate a compelling description that:
        1. Highlights the project's purpose and value
        2. Showcases technical skills
        3. Mentions key features
        4. Is professional and concise (2-3 paragraphs)
        """
        
        messages = [
            SystemMessage(content="You are an expert at writing professional project descriptions for developer portfolios."),
            HumanMessage(content=prompt)
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"Error generating description: {str(e)}"
    
    def generate_readme(self, project_info):
        """
        Generate a README file
        
        Args:
            project_info: Dictionary with project information
        
        Returns:
            README content in markdown format
        """
        prompt = f"""Generate a professional README.md file in markdown format.
        
        Project Information:
        {project_info}
        
        Include:
        1. Project title and description
        2. Features list
        3. Installation instructions
        4. Usage guide
        5. Tech stack
        6. Contributing section (optional)
        7. License (MIT)
        
        Make it professional and well-structured.
        """
        
        messages = [
            SystemMessage(content="You are an expert at creating professional README files for GitHub projects."),
            HumanMessage(content=prompt)
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"Error generating README: {str(e)}"
    
    def generate_linkedin_post(self, project_name, description, tech_stack):
        """
        Generate a LinkedIn post about the project
        
        Args:
            project_name: Name of the project
            description: Project description
            tech_stack: Technologies used
        
        Returns:
            LinkedIn post content
        """
        tech_stack_str = ", ".join(tech_stack) if isinstance(tech_stack, list) else tech_stack
        
        prompt = f"""Create an engaging LinkedIn post about a new project.
        
        Project: {project_name}
        Description: {description}
        Tech Stack: {tech_stack_str}
        
        Make it:
        - Professional but engaging
        - Highlight key achievements
        - Include relevant hashtags
        - 2-3 paragraphs
        """
        
        messages = [
            SystemMessage(content="You are an expert at creating engaging LinkedIn posts for developers."),
            HumanMessage(content=prompt)
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"Error generating LinkedIn post: {str(e)}"


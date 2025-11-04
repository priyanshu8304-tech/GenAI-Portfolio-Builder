"""
README Generator Module
Creates professional README files for projects
"""
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from utils.config import Config

class ReadmeGenerator:
    """Generate professional README files"""
    
    def __init__(self):
        Config.validate()
        self.llm = ChatOpenAI(
            model=Config.MODEL_NAME,
            temperature=0.5,
            openai_api_key=Config.OPENAI_API_KEY
        )
    
    def generate(self, project_data):
        """
        Generate a README file
        
        Args:
            project_data: Dictionary containing project information
        
        Returns:
            README content in markdown
        """
        prompt = f"""Generate a comprehensive, professional README.md file in markdown format.

Project Details:
- Name: {project_data.get('name', 'Project')}
- Description: {project_data.get('description', '')}
- Technologies: {project_data.get('tech_stack', '')}
- Features: {project_data.get('features', '')}
- Installation: {project_data.get('installation', 'Standard installation')}
- Usage: {project_data.get('usage', '')}
- Author: {project_data.get('author', '')}

Include these sections:
1. Project Title (with emoji if appropriate)
2. Description
3. Features
4. Screenshots/Demo (placeholder)
5. Technologies Used
6. Installation
7. Usage
8. Contributing
9. License
10. Author/Contact

Make it professional, well-structured, and visually appealing with proper markdown formatting.
"""
        
        messages = [
            SystemMessage(content="You are an expert at creating professional README files for GitHub repositories. Use proper markdown formatting and make them visually appealing."),
            HumanMessage(content=prompt)
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"Error generating README: {str(e)}"
    
    def generate_minimal(self, project_name, description, tech_stack):
        """
        Generate a minimal README
        
        Args:
            project_name: Project name
            description: Project description
            tech_stack: Technologies used
        
        Returns:
            Minimal README content
        """
        prompt = f"""Generate a minimal but professional README.md:

Project: {project_name}
Description: {description}
Tech: {tech_stack}

Include: Title, Description, Tech Stack, Installation, Usage.
Keep it concise.
"""
        
        messages = [
            SystemMessage(content="Generate concise, professional README files."),
            HumanMessage(content=prompt)
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"Error generating README: {str(e)}"


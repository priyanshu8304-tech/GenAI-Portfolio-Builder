"""
GenAI Portfolio Builder - Main Streamlit Application
"""
import streamlit as st
import os
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_community.document_loaders import Docx2txtLoader

# Import modules
from modules.document_summarizer import DocumentSummarizer
from modules.code_explainer import CodeExplainer
from modules.portfolio_generator import PortfolioGenerator
from modules.qa_chatbot import QAChatbot
from modules.readme_generator import ReadmeGenerator
from utils.config import Config

# Page configuration
st.set_page_config(
    page_title="GenAI Portfolio Builder",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'qa_chatbot' not in st.session_state:
    st.session_state.qa_chatbot = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Create data directory
os.makedirs("data", exist_ok=True)

def load_document(file):
    """Load document based on file type"""
    file_extension = Path(file.name).suffix.lower()
    file_path = f"data/{file.name}"
    
    # Save uploaded file
    with open(file_path, "wb") as f:
        f.write(file.getbuffer())
    
    try:
        if file_extension == '.pdf':
            try:
                loader = PyPDFLoader(file_path)
                documents = loader.load()
            except ImportError as e:
                if "pypdf" in str(e).lower():
                    st.error("pypdf package not found. Please install it with: pip install pypdf")
                    return None
                raise
        elif file_extension == '.docx':
            loader = Docx2txtLoader(file_path)
            documents = loader.load()
        elif file_extension in ['.txt', '.md']:
            loader = TextLoader(file_path)
            documents = loader.load()
        else:
            st.error(f"Unsupported file type: {file_extension}")
            return None
        
        return documents
    except Exception as e:
        st.error(f"Error loading document: {str(e)}")
        return None

def main():
    """Main application"""
    
    # Header
    st.markdown('<h1 class="main-header">🚀 GenAI Portfolio Builder</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("📋 Navigation")
        page = st.radio(
            "Choose a feature:",
            ["🏠 Home", "📄 Document Summarizer", "💻 Code Explainer", 
             "📝 Portfolio Generator", "🤖 Q&A Chatbot", "📚 README Generator"]
        )
        
        st.markdown("---")
        st.header("⚙️ Settings")
        st.info("Make sure to set your OpenAI API key in the .env file")
        
        # Check API key
        try:
            Config.validate()
            st.success("✅ API Key configured")
        except ValueError as e:
            st.error(f"❌ {str(e)}")
    
    # Route to different pages
    if page == "🏠 Home":
        show_home()
    elif page == "📄 Document Summarizer":
        show_document_summarizer()
    elif page == "💻 Code Explainer":
        show_code_explainer()
    elif page == "📝 Portfolio Generator":
        show_portfolio_generator()
    elif page == "🤖 Q&A Chatbot":
        show_qa_chatbot()
    elif page == "📚 README Generator":
        show_readme_generator()

def show_home():
    """Home page"""
    st.header("Welcome to GenAI Portfolio Builder!")
    
    st.markdown("""
    This application demonstrates multiple GenAI capabilities and helps you build 
    your GenAI portfolio. Explore the features in the sidebar!
    
    ### 🎯 Features:
    
    #### 📄 Document Summarizer
    - Upload PDF, Word, or text files
    - Get concise or detailed summaries
    - Extract key points automatically
    
    #### 💻 Code Explainer
    - Explain what your code does
    - Get improvement suggestions
    - Learn best practices
    
    #### 📝 Portfolio Generator
    - Generate professional project descriptions
    - Create portfolio-ready content
    - Generate LinkedIn posts
    
    #### 🤖 Q&A Chatbot
    - Upload documents
    - Ask questions using RAG technology
    - Get accurate answers from your documents
    
    #### 📚 README Generator
    - Create professional README files
    - Multiple templates available
    - GitHub-ready format
    """)
    
    st.markdown("---")
    st.subheader("🚀 Quick Start")
    st.markdown("""
    1. Set up your OpenAI API key in `.env` file
    2. Install dependencies: `pip install -r requirements.txt`
    3. Run the app: `streamlit run app.py`
    4. Explore the features!
    """)

def show_document_summarizer():
    """Document Summarizer page"""
    st.header("📄 Document Summarizer")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        uploaded_file = st.file_uploader(
            "Upload a document",
            type=['pdf', 'docx', 'txt', 'md'],
            help="Upload PDF, Word, or text files"
        )
        
        text_input = st.text_area(
            "Or paste text directly",
            height=200,
            help="Paste your text here for summarization"
        )
    
    with col2:
        summary_type = st.selectbox(
            "Summary Type",
            ["concise", "detailed", "bullet_points"],
            help="Choose the type of summary you want"
        )
        
        extract_key_points = st.checkbox("Extract Key Points", value=False)
    
    if st.button("Summarize", type="primary"):
        if uploaded_file:
            with st.spinner("Loading and processing document..."):
                documents = load_document(uploaded_file)
                if documents:
                    text = "\n".join([doc.page_content for doc in documents])
                    summarizer = DocumentSummarizer()
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("📋 Summary")
                        summary = summarizer.summarize(text, summary_type)
                        st.write(summary)
                    
                    if extract_key_points:
                        with col2:
                            st.subheader("🔑 Key Points")
                            key_points = summarizer.extract_key_points(text)
                            st.write(key_points)
        
        elif text_input:
            with st.spinner("Generating summary..."):
                summarizer = DocumentSummarizer()
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("📋 Summary")
                    summary = summarizer.summarize(text_input, summary_type)
                    st.write(summary)
                
                if extract_key_points:
                    with col2:
                        st.subheader("🔑 Key Points")
                        key_points = summarizer.extract_key_points(text_input)
                        st.write(key_points)
        
        else:
            st.warning("Please upload a file or paste text to summarize")

def show_code_explainer():
    """Code Explainer page"""
    st.header("💻 Code Explainer")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        code = st.text_area(
            "Paste your code here",
            height=300,
            help="Enter the code you want to explain or improve"
        )
    
    with col2:
        language = st.selectbox(
            "Language",
            ["Auto-detect", "Python", "JavaScript", "Java", "C++", "Go", "Rust", "Other"]
        )
        
        action = st.radio(
            "What would you like?",
            ["Explain", "Improve", "Both"]
        )
    
    if st.button("Process Code", type="primary"):
        if code:
            with st.spinner("Processing code..."):
                explainer = CodeExplainer()
                lang = None if language == "Auto-detect" else language
                
                if action == "Explain":
                    result = explainer.explain(code, lang)
                    st.subheader("📖 Explanation")
                    st.markdown(result)
                
                elif action == "Improve":
                    result = explainer.improve(code, lang)
                    st.subheader("✨ Improved Code")
                    st.markdown(result)
                
                else:  # Both
                    result = explainer.explain_and_improve(code, lang)
                    st.markdown(result)
        else:
            st.warning("Please paste some code first")

def show_portfolio_generator():
    """Portfolio Generator page"""
    st.header("📝 Portfolio Generator")
    
    content_type = st.selectbox(
        "What would you like to generate?",
        ["Project Description", "LinkedIn Post", "Custom Content"]
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        project_name = st.text_input("Project Name", placeholder="My Awesome Project")
        description = st.text_area("Project Description", height=100)
    
    with col2:
        tech_stack = st.text_input(
            "Tech Stack (comma-separated)",
            placeholder="Python, React, OpenAI API"
        )
        features = st.text_area(
            "Key Features (one per line)",
            height=100,
            help="Enter each feature on a new line"
        )
    
    if st.button("Generate Content", type="primary"):
        if project_name and description:
            with st.spinner("Generating content..."):
                generator = PortfolioGenerator()
                tech_list = [t.strip() for t in tech_stack.split(",")] if tech_stack else []
                features_list = [f.strip() for f in features.split("\n") if f.strip()] if features else None
                
                if content_type == "Project Description":
                    result = generator.generate_project_description(
                        project_name, description, tech_list, features_list
                    )
                    st.subheader("📝 Generated Description")
                    st.write(result)
                
                elif content_type == "LinkedIn Post":
                    result = generator.generate_linkedin_post(
                        project_name, description, tech_list
                    )
                    st.subheader("💼 Generated LinkedIn Post")
                    st.write(result)
                
                else:
                    result = generator.generate_project_description(
                        project_name, description, tech_list, features_list
                    )
                    st.subheader("📝 Generated Content")
                    st.write(result)
                
                st.download_button(
                    "Download as Text",
                    result,
                    file_name=f"{project_name}_content.txt"
                )
        else:
            st.warning("Please fill in at least Project Name and Description")

def show_qa_chatbot():
    """Q&A Chatbot page"""
    st.header("🤖 Q&A Chatbot with RAG")
    
    # File upload section
    st.subheader("📤 Upload Documents")
    uploaded_files = st.file_uploader(
        "Upload documents for Q&A",
        type=['pdf', 'docx', 'txt', 'md'],
        accept_multiple_files=True,
        help="Upload multiple documents to build a knowledge base"
    )
    
    if uploaded_files:
        if st.button("Process Documents", type="primary"):
            with st.spinner("Processing documents and building knowledge base..."):
                all_documents = []
                for file in uploaded_files:
                    docs = load_document(file)
                    if docs:
                        all_documents.extend(docs)
                
                if all_documents:
                    chatbot = QAChatbot()
                    if chatbot.load_documents(all_documents):
                        st.session_state.qa_chatbot = chatbot
                        st.success(f"✅ Processed {len(all_documents)} document(s) successfully!")
                    else:
                        st.error("Failed to process documents")
    
    # Chat interface
    st.subheader("💬 Chat")
    
    if st.session_state.qa_chatbot:
        # Display chat history
        for i, (question, answer) in enumerate(st.session_state.chat_history):
            with st.chat_message("user"):
                st.write(question)
            with st.chat_message("assistant"):
                st.write(answer)
        
        # Chat input
        question = st.chat_input("Ask a question about your documents...")
        
        if question:
            # Add user question to chat
            st.chat_message("user").write(question)
            
            # Get answer
            with st.spinner("Thinking..."):
                result = st.session_state.qa_chatbot.ask(question)
                answer = result["answer"]
                
                # Display answer
                with st.chat_message("assistant"):
                    st.write(answer)
                    
                    if result.get("sources"):
                        with st.expander("📚 Source Documents"):
                            for i, source in enumerate(result["sources"], 1):
                                st.text(f"Source {i}: {source}")
            
            # Update chat history
            st.session_state.chat_history.append((question, answer))
        
        if st.button("Clear Chat History"):
            st.session_state.qa_chatbot.clear_memory()
            st.session_state.chat_history = []
            st.rerun()
    
    else:
        st.info("👆 Please upload and process documents first to start chatting")

def show_readme_generator():
    """README Generator page"""
    st.header("📚 README Generator")
    
    st.subheader("Project Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        project_name = st.text_input("Project Name *", placeholder="My Project")
        description = st.text_area("Description *", height=100, placeholder="A brief description of your project")
        tech_stack = st.text_input("Tech Stack *", placeholder="Python, Streamlit, OpenAI")
        author = st.text_input("Author", placeholder="Your Name")
    
    with col2:
        features = st.text_area(
            "Features (one per line) *",
            height=100,
            placeholder="Feature 1\nFeature 2\nFeature 3"
        )
        installation = st.text_area(
            "Installation Steps",
            height=80,
            placeholder="pip install -r requirements.txt"
        )
        usage = st.text_area("Usage Instructions", height=80, placeholder="streamlit run app.py")
    
    readme_type = st.radio(
        "README Type",
        ["Full README", "Minimal README"],
        horizontal=True
    )
    
    if st.button("Generate README", type="primary"):
        if project_name and description and tech_stack and features:
            with st.spinner("Generating README..."):
                generator = ReadmeGenerator()
                
                project_data = {
                    "name": project_name,
                    "description": description,
                    "tech_stack": tech_stack,
                    "features": features,
                    "installation": installation or "Standard installation",
                    "usage": usage or "Standard usage",
                    "author": author or ""
                }
                
                if readme_type == "Full README":
                    readme_content = generator.generate(project_data)
                else:
                    readme_content = generator.generate_minimal(
                        project_name, description, tech_stack
                    )
                
                st.subheader("📄 Generated README")
                st.markdown(readme_content)
                
                st.download_button(
                    "Download README.md",
                    readme_content,
                    file_name="README.md",
                    mime="text/markdown"
                )
        else:
            st.warning("Please fill in all required fields (*)")

if __name__ == "__main__":
    main()


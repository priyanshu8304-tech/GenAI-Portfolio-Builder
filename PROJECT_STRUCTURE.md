# Project Structure

```
Gen_AI/
│
├── app.py                      # Main Streamlit application (entry point)
│
├── modules/                     # Core GenAI modules
│   ├── __init__.py
│   ├── document_summarizer.py  # Document summarization using OpenAI
│   ├── code_explainer.py       # Code explanation and improvement
│   ├── portfolio_generator.py   # Portfolio content generation
│   ├── qa_chatbot.py          # Q&A chatbot with RAG
│   └── readme_generator.py    # README file generation
│
├── utils/                       # Utility modules
│   ├── __init__.py
│   ├── config.py              # Configuration management
│   └── embeddings.py          # Embedding utilities for RAG
│
├── data/                       # Data directory (auto-created)
│   ├── vector_store/          # FAISS vector store (auto-created)
│   └── [uploaded files]       # User uploaded documents
│
├── requirements.txt            # Python dependencies
├── .gitignore                 # Git ignore rules
├── env_template.txt           # Environment variables template
│
├── README.md                   # Main project documentation
├── SETUP_GUIDE.md             # Detailed setup instructions
└── PROJECT_STRUCTURE.md       # This file
```

## Module Descriptions

### Core Modules (`modules/`)

1. **document_summarizer.py**
   - Summarizes PDF, Word, and text documents
   - Supports multiple summary types (concise, detailed, bullet points)
   - Extracts key points from documents

2. **code_explainer.py**
   - Explains code functionality
   - Suggests code improvements
   - Provides best practices

3. **portfolio_generator.py**
   - Generates project descriptions
   - Creates LinkedIn posts
   - Builds portfolio content

4. **qa_chatbot.py**
   - Implements RAG (Retrieval Augmented Generation)
   - Allows Q&A over uploaded documents
   - Uses FAISS for vector storage

5. **readme_generator.py**
   - Generates professional README files
   - Multiple templates (full, minimal)
   - GitHub-ready format

### Utility Modules (`utils/`)

1. **config.py**
   - Manages environment variables
   - API key validation
   - Configuration settings

2. **embeddings.py**
   - Creates vector stores
   - Handles document embeddings
   - Manages FAISS operations

## How to Extend

### Adding a New Feature

1. Create a new module in `modules/`
2. Follow the existing pattern (class with `__init__` and methods)
3. Import and integrate in `app.py`
4. Add UI in the appropriate page function

### Example: Adding a Translation Module

```python
# modules/translator.py
from langchain_openai import ChatOpenAI
from utils.config import Config

class Translator:
    def __init__(self):
        Config.validate()
        self.llm = ChatOpenAI(...)
    
    def translate(self, text, target_language):
        # Implementation
        pass
```

Then add to `app.py`:
```python
from modules.translator import Translator
# ... add UI in a new page function
```

## Data Flow

1. **User Input** → Streamlit UI (`app.py`)
2. **Processing** → Module classes (`modules/`)
3. **API Calls** → OpenAI API (via LangChain)
4. **Results** → Display in Streamlit UI
5. **Storage** → Local files in `data/` directory

## Key Technologies

- **Streamlit**: Web UI framework
- **LangChain**: LLM orchestration
- **OpenAI API**: Language models
- **FAISS**: Vector database for RAG
- **Python-dotenv**: Environment management


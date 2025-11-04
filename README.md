# GenAI Portfolio Builder 🚀

A comprehensive GenAI application that demonstrates multiple AI capabilities including document summarization, code explanation, portfolio generation, and intelligent Q&A systems.

## Features

- 📄 **Document Summarizer** - Summarize PDFs, Word documents, and text files
- 💻 **Code Explainer** - Get detailed explanations and improvements for your code
- 📝 **Portfolio Generator** - Generate professional project descriptions and README files
- 🤖 **Q&A Chatbot** - Ask questions about your documents using RAG (Retrieval Augmented Generation)
- 📚 **README Generator** - Automatically create professional README files for your projects

## Tech Stack

- **Python** - Core programming language
- **Streamlit** - Web UI framework
- **OpenAI API** - Large Language Model integration
- **LangChain** - Framework for LLM applications
- **FAISS** - Vector database for RAG
- **Pandas** - Data manipulation

## Setup Instructions

### 1. Clone or Download the Project

```bash
cd Gen_AI
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

1. Copy `.env.example` to `.env`:
```bash
copy .env.example .env  # Windows
cp .env.example .env    # Mac/Linux
```

2. Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

You can get your API key from: https://platform.openai.com/api-keys

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## Usage Guide

### Document Summarizer
1. Upload a PDF, Word document, or paste text
2. Click "Summarize Document"
3. Get a concise summary with key points

### Code Explainer
1. Paste your code in the text area
2. Select what you want (explanation, improvement, or both)
3. Get detailed explanations and suggestions

### Portfolio Generator
1. Enter project details (name, description, tech stack)
2. Select the type of content to generate
3. Get professional portfolio-ready content

### Q&A Chatbot
1. Upload documents (PDF, Word, or text files)
2. The system will process and index them
3. Ask questions about your documents
4. Get accurate answers using RAG technology

### README Generator
1. Provide project information
2. Select template style
3. Generate a professional README file

## Project Structure

```
Gen_AI/
├── app.py                      # Main Streamlit application
├── modules/
│   ├── __init__.py
│   ├── document_summarizer.py  # Document summarization module
│   ├── code_explainer.py       # Code explanation module
│   ├── portfolio_generator.py  # Portfolio generation module
│   ├── qa_chatbot.py          # Q&A chatbot with RAG
│   └── readme_generator.py    # README generation module
├── utils/
│   ├── __init__.py
│   ├── config.py              # Configuration management
│   └── embeddings.py          # Embedding utilities
├── data/                       # Store uploaded documents (created automatically)
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## How This Project Helps Your GenAI Profile

1. **Demonstrates Multiple GenAI Skills**
   - Prompt engineering
   - RAG implementation
   - API integration
   - Multi-modal document processing

2. **Practical Application**
   - Real-world use cases
   - Production-ready structure
   - Clean code architecture

3. **Portfolio Ready**
   - Professional UI
   - Well-documented code
   - Easy to extend

4. **Learning Opportunities**
   - Understand LLM workflows
   - Learn vector databases
   - Master LangChain framework

## Customization

- Modify prompts in each module to suit your needs
- Add new features by creating modules in the `modules/` directory
- Customize the UI by editing `app.py`
- Add support for more document types

## Future Enhancements

- [ ] Support for images (OCR + vision models)
- [ ] Multi-language support
- [ ] Export functionality (PDF, Word)
- [ ] Integration with GitHub API
- [ ] Custom model fine-tuning support
- [ ] Batch processing capabilities

## License

MIT License - Feel free to use this project for your portfolio!

## Contributing

Contributions are welcome! Feel free to fork and submit pull requests.

## Contact

For questions or suggestions, please open an issue on GitHub.

---

**Built with ❤️ using GenAI technologies**


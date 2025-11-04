# Setup Guide

## Quick Setup

### 1. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

You can get your API key from: https://platform.openai.com/api-keys

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser at `http://localhost:8501`

## Troubleshooting

### Issue: "OPENAI_API_KEY not found"
**Solution:** Make sure you've created a `.env` file with your API key

### Issue: Import errors
**Solution:** Make sure all dependencies are installed: `pip install -r requirements.txt`

### Issue: Document loading fails
**Solution:** Make sure you have the required libraries:
- For PDF: `pypdf`
- For Word: `python-docx` and `docx2txt`

### Issue: FAISS installation fails
**Solution:** Try installing CPU version: `pip install faiss-cpu`

## Next Steps

1. Explore all features in the sidebar
2. Upload your own documents
3. Generate content for your portfolio
4. Customize the code for your needs

Happy building! 🚀


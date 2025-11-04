# 🚀 Quick Start Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Set Up API Key

1. Create a file named `.env` in the project root
2. Add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```
3. Get your API key from: https://platform.openai.com/api-keys

## Step 3: Run the App

```bash
streamlit run app.py
```

## Step 4: Explore Features

Open the sidebar and try:
- 📄 **Document Summarizer** - Upload a PDF or document
- 💻 **Code Explainer** - Paste some code
- 📝 **Portfolio Generator** - Generate project descriptions
- 🤖 **Q&A Chatbot** - Upload docs and ask questions
- 📚 **README Generator** - Create professional READMEs

## Troubleshooting

**Problem:** Import errors
- **Solution:** Make sure you activated your virtual environment and installed all dependencies

**Problem:** API key error
- **Solution:** Check that your `.env` file exists and has the correct key format

**Problem:** Document loading fails
- **Solution:** Make sure you have `pypdf` and `python-docx` installed

## Next Steps

1. Customize prompts in the modules
2. Add your own features
3. Deploy to Streamlit Cloud
4. Build your GenAI portfolio!

---

**Need help?** Check `README.md` and `SETUP_GUIDE.md` for detailed information.


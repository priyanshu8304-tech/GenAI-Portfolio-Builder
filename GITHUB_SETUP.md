# GitHub Setup Guide

## 🚀 Uploading Your GenAI Portfolio Builder to GitHub

### Step 1: Create a GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the **"+"** icon in the top right corner
3. Select **"New repository"**
4. Fill in the details:
   - **Repository name**: `genai-portfolio-builder` (or your preferred name)
   - **Description**: "A comprehensive GenAI application showcasing multiple AI capabilities including document summarization, code explanation, portfolio generation, Q&A chatbot, and README generation"
   - **Visibility**: Choose **Public** (recommended for portfolio) or **Private**
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
5. Click **"Create repository"**

### Step 2: Connect Your Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these commands in your terminal:

```bash
# Add the remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/genai-portfolio-builder.git

# Rename branch to main (if needed)
git branch -M main

# Push your code to GitHub
git push -u origin main
```

### Step 3: Verify .env is NOT Committed

**IMPORTANT**: Your `.env` file should NOT be uploaded to GitHub. Verify this:

```bash
git status
```

You should NOT see `.env` in the list. If you do see it, run:

```bash
git rm --cached .env
git commit -m "Remove .env from tracking"
```

### Step 4: Push to GitHub

```bash
git push -u origin main
```

If prompted for credentials:
- **Username**: Your GitHub username
- **Password**: Use a **Personal Access Token** (not your GitHub password)
  - Create one at: https://github.com/settings/tokens
  - Select "repo" scope

### Alternative: Using SSH (Recommended)

If you have SSH keys set up:

```bash
git remote add origin git@github.com:YOUR_USERNAME/genai-portfolio-builder.git
git push -u origin main
```

## 📝 What Gets Uploaded

✅ **Will be uploaded:**
- All Python code files
- README.md and documentation
- requirements.txt
- .gitignore
- Project structure files

❌ **Will NOT be uploaded (protected by .gitignore):**
- `.env` file (contains your API key - **SECRET**)
- `data/` directory (uploaded files)
- `__pycache__/` folders
- IDE settings
- Virtual environment folders

## 🔒 Security Checklist

Before pushing, ensure:
- [ ] `.env` file is NOT in git status
- [ ] No API keys are hardcoded in any files
- [ ] All sensitive information is in `.env` (which is ignored)
- [ ] You've reviewed all files before committing

## 📚 After Uploading

Once your code is on GitHub:

1. **Add Topics/Tags** to your repository:
   - `genai`
   - `streamlit`
   - `langchain`
   - `openai`
   - `rag`
   - `ai`
   - `portfolio`

2. **Add a Repository Description** highlighting key features

3. **Create a Release** (optional):
   - Go to Releases → Create a new release
   - Tag: v1.0.0
   - Title: "GenAI Portfolio Builder v1.0"

4. **Add Repository Topics** for better discoverability

## 🎯 Next Steps

1. **Share your repository** on LinkedIn, portfolio, or resume
2. **Add a live demo link** (if you deploy to Streamlit Cloud)
3. **Keep updating** with new features
4. **Add screenshots** to your README

## 📖 Useful Commands

```bash
# Check what will be committed
git status

# See what files are tracked
git ls-files

# View commit history
git log --oneline

# Update repository after making changes
git add .
git commit -m "Your commit message"
git push
```

## 🆘 Troubleshooting

**Error: "repository not found"**
- Check your repository URL
- Verify you have access to the repository

**Error: "authentication failed"**
- Use Personal Access Token instead of password
- Or set up SSH keys

**Error: "failed to push"**
- Make sure you've committed your changes first
- Check if you have write access to the repository

---

**Your code is now ready to showcase your GenAI skills! 🚀**


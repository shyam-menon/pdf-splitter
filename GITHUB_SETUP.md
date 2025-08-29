# GitHub Setup Instructions

## Option 1: Create Repository via GitHub Website

1. **Go to GitHub.com and log in to your account**

2. **Create a new repository:**
   - Click the "+" icon in the top right corner
   - Select "New repository"
   - Repository name: `pdf-splitter`
   - Description: `A comprehensive PDF splitting application with both GUI and CLI interfaces. Split PDF files into individual pages, chunks, or custom page ranges.`
   - Make it Public (or Private if you prefer)
   - **DO NOT** check "Add a README file" (we already have one)
   - **DO NOT** check "Add .gitignore" (we already have one)
   - Click "Create repository"

3. **After creating the repository, GitHub will show you commands to push existing code:**

## Option 2: Use these commands to push your code

After creating the repository on GitHub, run these commands in your terminal:

```powershell
# Navigate to your project directory
cd "C:\Code\Personal\PDF split"

# Add the GitHub repository as remote origin
git remote add origin https://github.com/YOUR_USERNAME/pdf-splitter.git

# Rename the default branch to main (GitHub's new default)
git branch -M main

# Push your code to GitHub
git push -u origin main
```

**Replace `YOUR_USERNAME` with your actual GitHub username.**

## Option 3: Using GitHub CLI (if you want to install it)

If you prefer to use GitHub CLI, you can install it from: https://cli.github.com/

Then run:
```powershell
gh repo create pdf-splitter --public --description "A comprehensive PDF splitting application with both GUI and CLI interfaces"
git remote add origin https://github.com/YOUR_USERNAME/pdf-splitter.git
git branch -M main
git push -u origin main
```

## Next Steps After Creating Repository

1. **Verify the upload:** Go to your GitHub repository page to confirm all files are there
2. **Add topics/tags:** On your repo page, click the gear icon next to "About" and add relevant topics like: `pdf`, `python`, `gui`, `cli`, `pdf-manipulation`, `tkinter`
3. **Consider adding a license:** You can add a license file (like MIT License) through GitHub's interface

## Repository Structure on GitHub

Your repository will contain:
- `pdf_splitter.py` - GUI application
- `pdf_splitter_cli.py` - CLI application  
- `README.md` - Documentation
- `requirements.txt` - Dependencies
- `run_gui.bat` - Windows launcher
- `test_splitter.py` - Test script
- `.gitignore` - Git ignore rules

## Making Future Updates

To update your repository with new changes:
```powershell
cd "C:\Code\Personal\PDF split"
git add .
git commit -m "Description of your changes"
git push
```

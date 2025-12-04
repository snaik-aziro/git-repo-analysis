# 🌐 Git Documentation Agent - Web UI

A beautiful web interface for generating comprehensive documentation from Git repositories using AI.

## 🚀 Quick Start

### 1. Make sure you have the API key set up

If you haven't already, create a `.env` file:

```bash
echo "GEMINI_API_KEY=your_key_here" > .env
```

### 2. Install Gradio (if not installed)

```bash
pip install -r requirements.txt
```

### 3. Launch the UI

**Option A - Using the launcher script:**

On Mac/Linux:
```bash
./run_ui.sh
```

On Windows:
```bash
run_ui.bat
```

**Option B - Direct launch:**
```bash
python app.py
```

### 4. Open in Browser

The UI will automatically open at: **http://localhost:7860**

---

## 🎨 Features

### Beautiful Interface
- ✨ Modern, clean design with intuitive layout
- 🎯 Simple input field for Git repository URLs
- 📊 Real-time progress indicators
- 📑 Tabbed interface for analysis and documentation

### Smart Analysis
- 🔍 Analyzes repository structure automatically
- 📈 Shows file statistics and distribution
- 🎯 Identifies main files, config files, and documentation
- 💡 Reads and processes important code files

### AI-Powered Documentation
- 🤖 Uses Google Gemini AI for intelligent analysis
- 📚 Generates comprehensive documentation sections
- 💾 Automatically saves documentation as markdown file
- 🌍 Supports 30+ programming languages

---

## 📖 How to Use

1. **Enter Repository URL**
   - Paste any public Git repository URL
   - Examples: GitHub, GitLab, Bitbucket

2. **Click "Generate Documentation"**
   - The AI will clone and analyze the repository
   - Progress is shown in real-time

3. **View Results**
   - **Analysis Tab**: See repository statistics and structure
   - **Documentation Tab**: Read the generated documentation
   - File is automatically saved to disk

---

## 🎯 Example Repositories to Try

Click the examples in the UI or try these:

- **Flask**: `https://github.com/pallets/flask`
- **FastAPI**: `https://github.com/fastapi/fastapi`
- **Requests**: `https://github.com/requests/requests`
- **Django**: `https://github.com/django/django`

---

## 🖼️ UI Layout

```
┌─────────────────────────────────────────────────────────┐
│  🤖 Git Repository Documentation Agent                  │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Git Repository URL                                     │
│  ┌─────────────────────────────────────────────────┐   │
│  │ https://github.com/username/repo                │   │
│  └─────────────────────────────────────────────────┘   │
│                                                         │
│         [🚀 Generate Documentation]                     │
│                                                         │
├─────────────────────────────────────────────────────────┤
│  Status: ✅ Documentation Generated Successfully!       │
├─────────────────────────────────────────────────────────┤
│  ┌─────────────┬──────────────────────────────────┐    │
│  │ 📊 Analysis │ 📚 Documentation                  │    │
│  ├─────────────┴──────────────────────────────────┤    │
│  │                                                 │    │
│  │  [Analysis results or documentation shown here] │    │
│  │                                                 │    │
│  └─────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

---

## ⚡ Features in Detail

### Input Section
- Text field for Git repository URL
- Validation for proper Git URLs
- Example repositories for quick testing

### Progress Tracking
Shows real-time progress:
- 📥 Cloning repository
- 🔍 Analyzing structure
- 📖 Reading files
- 🤖 Generating documentation

### Analysis Tab
Displays:
- Total files and lines of code
- File type distribution
- Main entry points
- Configuration files
- Project structure overview

### Documentation Tab
Shows the complete generated documentation with sections:
- Overview
- Project Structure
- Architecture & Flow
- Installation Guide
- Usage Examples
- Important Functions
- Code Examples
- API Documentation
- Dependencies
- And more!

---

## 🛠️ Configuration

### Port Configuration

Default port is **7860**. To change, edit `app.py`:

```python
demo.launch(
    server_port=8080,  # Change this
    ...
)
```

### Sharing

To create a public share link, edit `app.py`:

```python
demo.launch(
    share=True,  # Change to True
    ...
)
```

This creates a temporary public URL (valid for 72 hours).

---

## 🎨 Customization

### Theme

The UI uses Gradio's Soft theme. To change, edit `app.py`:

```python
with gr.Blocks(theme=gr.themes.Glass()) as demo:  # Try different themes
```

Available themes:
- `gr.themes.Soft()` (default)
- `gr.themes.Glass()`
- `gr.themes.Monochrome()`
- `gr.themes.Default()`

### Custom CSS

Modify the CSS in `app.py` to customize appearance:

```python
css = """
.gradio-container {
    font-family: 'Your Font', sans-serif;
    /* Add your custom styles */
}
"""
```

---

## 💡 Tips

1. **Start Small**: Test with smaller repositories first (< 100 files)
2. **Network**: Ensure stable internet connection for cloning
3. **API Limits**: Be aware of Gemini API rate limits
4. **File Limit**: Agent processes up to 15 key files to stay within token limits
5. **Save Location**: Documentation files are saved in the current directory

---

## 🐛 Troubleshooting

### "GEMINI_API_KEY not found"
- Create a `.env` file with your API key
- Make sure it's in the same directory as `app.py`

### "Cannot connect to UI"
- Check if port 7860 is available
- Try a different port in `app.py`
- Check firewall settings

### "Repository clone failed"
- Verify the repository URL is correct and public
- Check your internet connection
- Ensure Git is installed on your system

### Slow performance
- Large repositories take longer to process
- The AI analysis may take 1-5 minutes
- Try smaller repositories first

---

## 📱 Accessing from Other Devices

### Local Network Access

1. Find your computer's IP address:
   ```bash
   # Mac/Linux
   ifconfig | grep inet
   
   # Windows
   ipconfig
   ```

2. Update `app.py`:
   ```python
   demo.launch(
       server_name="0.0.0.0",  # Allow external access
       ...
   )
   ```

3. Access from other devices:
   ```
   http://YOUR_IP_ADDRESS:7860
   ```

---

## 🔐 Security Notes

- The UI runs locally by default (not publicly accessible)
- API keys are stored in `.env` (git-ignored)
- Repositories are cloned to temporary directories and cleaned up
- No data is stored or transmitted except to Gemini API

---

## 📊 Performance

Typical processing times:
- **Small repos** (< 50 files): 1-2 minutes
- **Medium repos** (50-200 files): 2-4 minutes
- **Large repos** (> 200 files): 3-5 minutes

Processing includes:
- Cloning repository
- Analyzing structure
- Reading key files
- AI generation

---

## 🚀 Advanced Usage

### Custom File Limits

Edit `app.py` to read more/fewer files:

```python
file_contents = self.read_important_files(
    temp_dir, 
    structure, 
    max_files=20,  # Change this
    progress=progress
)
```

### Batch Processing

The UI processes one repo at a time. For batch processing, use the CLI:

```bash
python git_doc_agent.py https://github.com/repo1
python git_doc_agent.py https://github.com/repo2
```

---

## 📚 Additional Resources

- Main Documentation: `README.md`
- Quick Start: `QUICKSTART.md`
- CLI Usage: `git_doc_agent.py --help`
- Code Examples: `example_usage.py`

---

## 🆘 Support

Need help?
1. Check the troubleshooting section above
2. Review `README.md` for detailed documentation
3. Run `python test_agent.py` to verify setup
4. Check that all dependencies are installed

---

**Enjoy generating documentation! 📚✨**


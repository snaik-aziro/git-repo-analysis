# 🚀 Launch Your Web UI

## Quick Start (2 Steps!)

### Step 1: Install Gradio

In your terminal (where you have the `(agents)` or `(venv)` environment active):

```bash
pip install gradio
```

### Step 2: Launch the UI

```bash
cd /Users/sagar.naik/Desktop/projects/git_agent
python app.py
```

The UI will open at: **http://localhost:7860**

---

## 🎨 What You'll Get

A beautiful web interface with:

### 🎯 **Input Section**
- Text field to paste any Git repository URL
- Example repositories for quick testing
- Generate button to start the process

### 📊 **Real-time Progress**
Watch the agent work:
- 📥 Cloning repository
- 🔍 Analyzing structure  
- 📖 Reading important files
- 🤖 Generating documentation with AI

### 📑 **Results in Tabs**

**Analysis Tab:**
- Total files and lines of code
- File type distribution
- Main files detected
- Configuration files found
- Project structure overview

**Documentation Tab:**
- Complete generated documentation
- All sections formatted in markdown
- Ready to read or copy

### 💾 **Auto-Save**
- Documentation automatically saved as `.md` file
- Filename includes repo name and timestamp
- Example: `flask_documentation_20251204_123456.md`

---

## 🎬 Example Flow

1. **Open browser** → http://localhost:7860
2. **Paste URL** → `https://github.com/pallets/flask`
3. **Click "Generate Documentation"** → Watch the magic happen!
4. **View Results** → Switch between Analysis and Documentation tabs
5. **Done!** → File is saved automatically

---

## 🌟 Features

✅ **Beautiful UI** - Modern, clean Gradio interface
✅ **Progress Tracking** - See each step in real-time
✅ **Dual View** - Analysis + Documentation tabs
✅ **Auto-Save** - Documentation saved automatically
✅ **Examples** - Pre-loaded example repositories
✅ **Responsive** - Works on desktop and tablet
✅ **No Setup** - Just install Gradio and run!

---

## 💡 Try These Example Repos

- `https://github.com/pallets/flask` - Flask framework (small, fast)
- `https://github.com/fastapi/fastapi` - FastAPI framework
- `https://github.com/requests/requests` - Requests library
- Your own repository!

---

## 🎨 UI Preview

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        🤖 Git Repository Documentation Agent                 ║
║                                                              ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  Git Repository URL:                                         ║
║  ┌────────────────────────────────────────────────────┐     ║
║  │ https://github.com/pallets/flask                   │     ║
║  └────────────────────────────────────────────────────┘     ║
║                                                              ║
║              [ 🚀 Generate Documentation ]                   ║
║                                                              ║
╠══════════════════════════════════════════════════════════════╣
║  ✅ Documentation Generated Successfully!                    ║
║  📁 Saved to: flask_documentation_20251204_123456.md        ║
╠══════════════════════════════════════════════════════════════╣
║  ┌──────────────┬────────────────────────────────────┐      ║
║  │ 📊 Analysis  │ 📚 Documentation                    │      ║
║  ├──────────────┴────────────────────────────────────┤      ║
║  │                                                    │      ║
║  │  ## Repository Analysis                            │      ║
║  │                                                    │      ║
║  │  **Total Files:** 245                              │      ║
║  │  **Total Lines:** 12,384                           │      ║
║  │  **File Types:** 12                                │      ║
║  │                                                    │      ║
║  │  ### Main Files                                    │      ║
║  │  - src/flask/app.py                                │      ║
║  │  - src/flask/__init__.py                           │      ║
║  │  ...                                               │      ║
║  │                                                    │      ║
║  └────────────────────────────────────────────────────┘      ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 🛠️ Troubleshooting

**Can't install Gradio?**
```bash
pip install --upgrade pip
pip install gradio
```

**Port already in use?**
Edit `app.py` and change `server_port=7860` to another port like `8080`

**UI not loading?**
- Check firewall settings
- Try opening http://127.0.0.1:7860 directly
- Look at terminal output for errors

---

## 🚀 You're All Set!

Just run:

```bash
pip install gradio
python app.py
```

Then open: **http://localhost:7860**

**Enjoy your new UI!** 🎉


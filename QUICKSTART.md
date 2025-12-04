# Quick Start Guide 🚀

Get started with the Git Documentation Agent in 5 minutes!

## Step 1: Install Dependencies

```bash
cd git_agent
pip install -r requirements.txt
```

## Step 2: Set Up Your API Key

1. Get your Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

2. Create a `.env` file:

```bash
echo "GEMINI_API_KEY=your_actual_api_key_here" > .env
```

Or copy the template:
```bash
cp env_template.txt .env
# Then edit .env and add your API key
```

## Step 3: Run Your First Documentation Generation

```bash
python git_doc_agent.py https://github.com/pallets/flask
```

That's it! The agent will:
- ✅ Clone the repository
- ✅ Analyze its structure
- ✅ Generate comprehensive documentation
- ✅ Save it as a markdown file
- ✅ Clean up temporary files

## Example Output

Your documentation will be saved as something like:
```
flask_documentation_20231204_143022.md
```

## Common Use Cases

### 1. Quick Repository Overview
```bash
python git_doc_agent.py https://github.com/username/repo
```

### 2. Custom Output Location
```bash
python git_doc_agent.py https://github.com/username/repo -o my_docs/project.md
```

### 3. Keep Clone for Further Analysis
```bash
python git_doc_agent.py https://github.com/username/repo --keep-clone
```

## Using in Your Python Code

```python
from git_doc_agent import GitDocAgent

agent = GitDocAgent()
doc_file = agent.process_repository('https://github.com/username/repo')
print(f"Done! Check {doc_file}")
```

## What You'll Get

The generated documentation includes:

- 📋 **Overview** - What the project does
- 🏗️ **Architecture** - How it's structured
- 🚀 **Setup Instructions** - How to get started
- 💡 **Usage Examples** - How to use it
- 🔧 **Important Functions** - Key code components
- 📚 **API Documentation** - Endpoints and interfaces
- 🎯 **Use Cases** - Real-world applications

## Tips

1. **Start Small**: Try with small repositories first to understand the output
2. **Check File Size**: Large repositories may take longer to process
3. **API Limits**: Be aware of Gemini API rate limits
4. **Save Docs**: Keep generated docs in a dedicated folder

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [example_usage.py](example_usage.py) for programmatic usage
- Customize the agent for your specific needs

## Troubleshooting

**Problem**: "GEMINI_API_KEY not found"
**Solution**: Make sure your `.env` file exists and contains your API key

**Problem**: "Error cloning repository"
**Solution**: Check the URL and your internet connection

**Problem**: Repository too large
**Solution**: The agent automatically limits file reading, but very large repos may still take time

## Need Help?

- Check the [README.md](README.md) for detailed information
- Review [example_usage.py](example_usage.py) for code examples
- Open an issue if you encounter problems

---

Happy documenting! 📚✨


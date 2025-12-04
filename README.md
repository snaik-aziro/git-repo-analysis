# Git Repository Documentation Agent 🤖📚

An AI-powered agent that analyzes Git repositories and automatically generates comprehensive documentation using Google's Gemini AI.

## Features ✨

- **Automatic Repository Analysis**: Clones and analyzes any Git repository
- **Intelligent Structure Detection**: Identifies main files, config files, and important components
- **AI-Powered Documentation**: Uses Gemini 1.5 Pro to generate detailed documentation
- **Comprehensive Coverage**: Includes flow, usage, use cases, functions, and examples
- **Beautiful CLI**: Rich terminal interface with progress indicators and colored output
- **Flexible Output**: Customizable output paths and file names

## Installation 🚀

1. **Install dependencies:**

```bash
pip install -r requirements.txt
```

2. **Set up your environment:**

Create a `.env` file in the `git_agent` folder:

```bash
cp .env.example .env
```

3. **Add your Gemini API Key:**

Edit `.env` and add your API key:

```
GEMINI_API_KEY=your_actual_api_key_here
```

To get a Gemini API key:
- Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
- Sign in with your Google account
- Click "Get API Key" to generate a new key

## Usage 📖

### Basic Usage

```bash
python git_doc_agent.py https://github.com/username/repository
```

### Specify Output File

```bash
python git_doc_agent.py https://github.com/username/repository -o my_docs.md
```

### Keep Cloned Repository

```bash
python git_doc_agent.py https://github.com/username/repository --keep-clone
```

### Provide API Key via Command Line

```bash
python git_doc_agent.py https://github.com/username/repository --api-key YOUR_API_KEY
```

## Usage as Python Module 🐍

You can also use the agent programmatically in your Python code:

```python
from git_doc_agent import GitDocAgent

# Initialize the agent
agent = GitDocAgent()

# Process a repository
output_file = agent.process_repository(
    repo_url='https://github.com/username/repository',
    output_path='docs/repository_docs.md',
    keep_clone=False
)

print(f"Documentation saved to: {output_file}")
```

## Generated Documentation Structure 📄

The agent generates markdown documentation with the following sections:

1. **Overview** - High-level description and purpose
2. **Project Structure** - Directory organization and layout
3. **Flow and Architecture** - How components interact
4. **Installation and Setup** - Setup instructions
5. **Usage** - How to use the project with examples
6. **Use Cases** - Main scenarios and applications
7. **Important Functions and Components** - Key code elements
8. **Code Examples** - Practical usage examples
9. **API Documentation** - Endpoints/interfaces (if applicable)
10. **Dependencies** - Required packages and libraries
11. **Contributing** - Contribution guidelines
12. **Additional Notes** - Other important information

## How It Works 🔍

1. **Clone**: Downloads the repository to a temporary location
2. **Analyze**: Scans the repository structure and identifies important files
3. **Extract**: Reads key files including main code, configs, and documentation
4. **Generate**: Uses Gemini AI to analyze and create comprehensive documentation
5. **Save**: Outputs the documentation as a formatted markdown file
6. **Cleanup**: Removes temporary files (unless `--keep-clone` is used)

## Supported File Types 📝

The agent analyzes various file types including:

- **Python**: `.py`
- **JavaScript/TypeScript**: `.js`, `.ts`, `.jsx`, `.tsx`
- **Web**: `.html`, `.css`, `.vue`
- **Config**: `.json`, `.yaml`, `.yml`, `.toml`
- **Documentation**: `.md`, `.rst`, `.txt`
- **And many more...**

## Examples 🎯

### Example 1: Analyze a Python Project

```bash
python git_doc_agent.py https://github.com/flask/flask -o flask_docs.md
```

### Example 2: Analyze a JavaScript Project

```bash
python git_doc_agent.py https://github.com/expressjs/express
```

### Example 3: Analyze Your Own Private Repo

```bash
python git_doc_agent.py https://github.com/yourname/private-repo
```

## Configuration ⚙️

### Environment Variables

- `GEMINI_API_KEY`: Your Google Gemini API key (required)

### Customization

You can customize the agent by modifying:

- `code_extensions`: Add or remove file types to analyze
- `ignore_dirs`: Add or remove directories to skip
- `max_files`: Change the maximum number of files to read (default: 20)

## Limitations ⚠️

- Large repositories may take longer to process
- Very large files are truncated to prevent token overflow
- Requires internet connection for API calls
- API rate limits apply based on your Gemini plan

## Troubleshooting 🔧

### "GEMINI_API_KEY not found"
- Make sure you've created a `.env` file with your API key
- Check that the `.env` file is in the same directory as the script

### "Error cloning repository"
- Verify the repository URL is correct
- Check your internet connection
- For private repos, ensure you have access credentials

### "Error generating documentation"
- Check your API key is valid
- Ensure you haven't exceeded API rate limits
- Try with a smaller repository first

## Requirements 📋

- Python 3.8+
- Git installed on your system
- Google Gemini API key
- Internet connection

## License 📄

This project follows the same license as the parent repository.

## Contributing 🤝

Contributions are welcome! Feel free to:

- Report bugs
- Suggest features
- Submit pull requests

## Support 💬

If you encounter any issues or have questions, please open an issue in the repository.

---

Made with ❤️ using Google Gemini AI


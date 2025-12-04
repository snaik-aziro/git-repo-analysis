"""
Git Documentation Agent - Web UI

A beautiful web interface for the Git Documentation Agent using Gradio.
Allows users to input Git repository URLs and generate comprehensive documentation.
"""

import os
import sys
import tempfile
import shutil
from datetime import datetime
from pathlib import Path
from typing import Optional, Tuple

import gradio as gr
import google.generativeai as genai
from dotenv import load_dotenv
from git import Repo
from rich.console import Console

# Load environment variables
load_dotenv()

# Initialize console for logging
console = Console()


class GitDocAgentUI:
    """UI wrapper for the Git Documentation Agent."""
    
    def __init__(self):
        """Initialize the agent UI."""
        self.api_key = os.getenv('GEMINI_API_KEY')
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in .env file")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Get available model
        try:
            available_models = [m for m in genai.list_models() 
                              if 'generateContent' in m.supported_generation_methods]
            if not available_models:
                raise ValueError("No models available")
            
            model_name = available_models[0].name
            self.model = genai.GenerativeModel(model_name)
            self.model_name = model_name
        except Exception as e:
            # Fallback
            for model_name in ['gemini-1.5-flash', 'models/gemini-1.5-flash']:
                try:
                    self.model = genai.GenerativeModel(model_name)
                    self.model_name = model_name
                    break
                except:
                    continue
        
        # Supported extensions and ignored directories
        self.code_extensions = {
            '.py', '.js', '.ts', '.jsx', '.tsx', '.java', '.cpp', '.c', '.h',
            '.hpp', '.cs', '.go', '.rs', '.rb', '.php', '.swift', '.kt',
            '.scala', '.r', '.m', '.mm', '.sh', '.bash', '.zsh', '.sql',
            '.html', '.css', '.scss', '.sass', '.less', '.vue', '.json',
            '.yaml', '.yml', '.xml', '.toml', '.ini', '.md', '.rst', '.txt'
        }
        
        self.ignore_dirs = {
            '.git', 'node_modules', '__pycache__', '.pytest_cache', 
            'venv', 'env', '.env', 'build', 'dist', '.idea', '.vscode',
            'target', 'bin', 'obj', 'out', '.gradle', '.next', 'coverage',
            '.nyc_output', 'logs', 'tmp', 'temp', '.cache'
        }
    
    def clone_repository(self, repo_url: str, progress=None) -> Tuple[str, str]:
        """Clone a Git repository."""
        try:
            if progress:
                progress(0.1, desc="Cloning repository...")
            target_dir = tempfile.mkdtemp(prefix='git_doc_agent_')
            Repo.clone_from(repo_url, target_dir)
            if progress:
                progress(0.2, desc="Repository cloned successfully")
            return target_dir, None
        except Exception as e:
            return None, f"Error cloning repository: {str(e)}"
    
    def analyze_structure(self, repo_path: str, progress=None) -> Tuple[dict, str]:
        """Analyze the repository structure."""
        try:
            if progress:
                progress(0.3, desc="Analyzing repository structure...")
            
            repo_path = Path(repo_path)
            structure = {
                'files': [],
                'directories': [],
                'file_types': {},
                'total_files': 0,
                'total_lines': 0,
                'main_files': [],
                'config_files': [],
                'documentation_files': []
            }
            
            for item in repo_path.rglob('*'):
                if any(ignored in item.parts for ignored in self.ignore_dirs):
                    continue
                
                if item.is_file():
                    relative_path = item.relative_to(repo_path)
                    structure['files'].append(str(relative_path))
                    structure['total_files'] += 1
                    
                    ext = item.suffix.lower()
                    if ext in self.code_extensions:
                        structure['file_types'][ext] = structure['file_types'].get(ext, 0) + 1
                    
                    try:
                        with open(item, 'r', encoding='utf-8', errors='ignore') as f:
                            lines = len(f.readlines())
                            structure['total_lines'] += lines
                    except:
                        pass
                    
                    filename = item.name.lower()
                    if filename in ['main.py', 'app.py', 'index.js', 'index.ts', 'main.js', 
                                   'main.ts', 'server.py', 'server.js', '__init__.py']:
                        structure['main_files'].append(str(relative_path))
                    
                    if filename in ['package.json', 'requirements.txt', 'setup.py', 'pyproject.toml',
                                   'cargo.toml', 'go.mod', 'pom.xml', 'build.gradle', 'dockerfile',
                                   '.env.example', 'docker-compose.yml', 'makefile']:
                        structure['config_files'].append(str(relative_path))
                    
                    if ext in ['.md', '.rst', '.txt'] and 'doc' in filename:
                        structure['documentation_files'].append(str(relative_path))
            
            if progress:
                progress(0.4, desc=f"Found {structure['total_files']} files")
            
            # Create analysis summary
            summary = f"""## Repository Analysis

**Total Files:** {structure['total_files']}
**Total Lines of Code:** {structure['total_lines']:,}
**File Types:** {len(structure['file_types'])}

### Main Files
{chr(10).join('- ' + f for f in structure['main_files'][:10]) if structure['main_files'] else '- None detected'}

### Configuration Files
{chr(10).join('- ' + f for f in structure['config_files'][:10]) if structure['config_files'] else '- None detected'}

### File Type Distribution
{chr(10).join(f'- {ext}: {count} files' for ext, count in sorted(structure['file_types'].items(), key=lambda x: x[1], reverse=True)[:10])}
"""
            
            return structure, summary
            
        except Exception as e:
            return None, f"Error analyzing structure: {str(e)}"
    
    def read_important_files(self, repo_path: str, structure: dict, 
                            max_files: int = 15, progress=None) -> str:
        """Read contents of important files."""
        try:
            if progress:
                progress(0.5, desc="Reading important files...")
            
            repo_path = Path(repo_path)
            contents = []
            files_to_read = []
            
            files_to_read.extend(structure['main_files'])
            files_to_read.extend(structure['config_files'])
            files_to_read.extend(structure['documentation_files'])
            
            for file_path in structure['files'][:max_files]:
                if file_path not in files_to_read:
                    ext = Path(file_path).suffix
                    if ext in self.code_extensions:
                        files_to_read.append(file_path)
                
                if len(files_to_read) >= max_files:
                    break
            
            for idx, file_path in enumerate(files_to_read[:max_files]):
                if progress:
                    progress(0.5 + (idx / max_files) * 0.2, 
                            desc=f"Reading files ({idx+1}/{len(files_to_read[:max_files])})")
                
                full_path = repo_path / file_path
                try:
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        if len(content) > 8000:
                            content = content[:8000] + "\n... (truncated)"
                        
                        contents.append(f"\n## File: {file_path}\n```\n{content}\n```\n")
                except:
                    pass
            
            return "\n".join(contents)
            
        except Exception as e:
            return f"Error reading files: {str(e)}"
    
    def generate_documentation(self, repo_url: str, structure: dict, 
                              file_contents: str, progress=None) -> str:
        """Generate documentation using Gemini."""
        try:
            if progress:
                progress(0.7, desc="Generating documentation with AI...")
            
            prompt = f"""
You are an expert software documentation writer. Analyze the following Git repository and create 
comprehensive documentation.

Repository URL: {repo_url}

Repository Structure:
- Total Files: {structure['total_files']}
- Total Lines of Code: {structure['total_lines']}
- File Types: {structure['file_types']}
- Main Files: {structure['main_files']}

Key Files Content:
{file_contents}

Generate comprehensive documentation in Markdown format with these sections:

# Repository Documentation

## Overview
High-level overview of the project's purpose and goals.

## Project Structure
Main directories and their purposes.

## Flow and Architecture
How components interact and the architecture pattern.

## Installation and Setup
Clear installation instructions.

## Usage
How to use the project with examples.

## Use Cases
Main use cases and scenarios.

## Important Functions and Components
Key functions, classes, and components with:
- Name and purpose
- Key parameters
- Location in codebase

## Code Examples
Practical examples showing key features.

## API Documentation (if applicable)
Main endpoints or public interfaces.

## Dependencies
Main dependencies and their purposes.

## Contributing
Contribution guidelines if available.

## Additional Notes
Any other important information.

Be specific, clear, and actionable. Use code blocks where appropriate.
"""
            
            response = self.model.generate_content(prompt)
            if progress:
                progress(0.95, desc="Documentation generated!")
            
            return response.text
            
        except Exception as e:
            return f"Error generating documentation: {str(e)}"
    
    def process_repository(self, repo_url: str, progress=None) -> Tuple[str, str, str]:
        """Process a repository and generate documentation."""
        temp_dir = None
        
        try:
            # Validate URL
            if not repo_url or not repo_url.strip():
                return "❌ Error: Please provide a repository URL", "", ""
            
            if not ('github.com' in repo_url or 'gitlab.com' in repo_url or '.git' in repo_url):
                return "❌ Error: Please provide a valid Git repository URL", "", ""
            
            if progress:
                progress(0, desc="Starting analysis...")
            
            # Clone repository
            temp_dir, error = self.clone_repository(repo_url, progress)
            if error:
                return f"❌ {error}", "", ""
            
            # Analyze structure
            structure, analysis_summary = self.analyze_structure(temp_dir, progress)
            if isinstance(structure, str):  # Error case
                return f"❌ {analysis_summary}", "", ""
            
            # Read important files
            file_contents = self.read_important_files(temp_dir, structure, progress=progress)
            
            # Generate documentation
            documentation = self.generate_documentation(repo_url, structure, file_contents, progress)
            
            # Save to file
            repo_name = repo_url.rstrip('/').split('/')[-1].replace('.git', '')
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_file = f"{repo_name}_documentation_{timestamp}.md"
            
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(documentation)
            
            if progress:
                progress(1.0, desc="Complete!")
            
            success_message = f"""✅ **Documentation Generated Successfully!**

📁 Saved to: `{output_file}`
📊 Analyzed {structure['total_files']} files ({structure['total_lines']:,} lines of code)
🤖 Model used: {self.model_name}
"""
            
            return success_message, analysis_summary, documentation
            
        except Exception as e:
            return f"❌ Error: {str(e)}", "", ""
        
        finally:
            # Cleanup
            if temp_dir:
                try:
                    shutil.rmtree(temp_dir)
                except:
                    pass


def create_ui():
    """Create the Gradio UI."""
    
    # Initialize agent
    try:
        agent = GitDocAgentUI()
    except Exception as e:
        print(f"Error initializing agent: {e}")
        print("Make sure GEMINI_API_KEY is set in .env file")
        sys.exit(1)
    
    # Create interface
    with gr.Blocks(title="Git Documentation Agent") as demo:
        gr.Markdown("""
        # 🤖 Git Repository Documentation Agent
        
        Generate comprehensive documentation for any Git repository using AI!
        
        Simply paste a repository URL and let the AI analyze the code structure, 
        identify important components, and create detailed documentation.
        """)
        
        with gr.Row():
            with gr.Column(scale=3):
                repo_input = gr.Textbox(
                    label="Git Repository URL",
                    placeholder="https://github.com/username/repository",
                    lines=1,
                    info="Enter any public Git repository URL (GitHub, GitLab, etc.)"
                )
            with gr.Column(scale=1):
                generate_btn = gr.Button("🚀 Generate Documentation", variant="primary", size="lg")
        
        status_output = gr.Markdown(label="Status")
        
        with gr.Tabs():
            with gr.Tab("📊 Analysis"):
                analysis_output = gr.Markdown(label="Repository Analysis")
            
            with gr.Tab("📚 Documentation"):
                doc_output = gr.Markdown(label="Generated Documentation")
        
        gr.Markdown("""
        ---
        ### 💡 Tips
        - Start with smaller repositories for faster results
        - The agent analyzes up to 15 key files to stay within AI token limits
        - Documentation is automatically saved as a markdown file
        - Supports 30+ programming languages
        
        ### 🌟 Example Repositories to Try
        - `https://github.com/pallets/flask` - Flask web framework
        - `https://github.com/fastapi/fastapi` - FastAPI framework
        - `https://github.com/django/django` - Django framework
        """)
        
        # Connect the button
        generate_btn.click(
            fn=agent.process_repository,
            inputs=[repo_input],
            outputs=[status_output, analysis_output, doc_output]
        )
        
        # Example inputs
        gr.Examples(
            examples=[
                ["https://github.com/pallets/flask"],
                ["https://github.com/fastapi/fastapi"],
                ["https://github.com/requests/requests"],
            ],
            inputs=repo_input,
            label="Quick Examples"
        )
    
    return demo


if __name__ == "__main__":
    demo = create_ui()
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )


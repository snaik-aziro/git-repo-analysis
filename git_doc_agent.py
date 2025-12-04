"""
Git Repository Documentation Agent

This agent uses Google's Gemini AI to analyze Git repositories and generate
comprehensive documentation including flow, usage, use cases, important functions,
and examples.
"""

import os
import sys
import shutil
import tempfile
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

import google.generativeai as genai
from dotenv import load_dotenv
from git import Repo
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich.markdown import Markdown

# Initialize Rich console for beautiful output
console = Console()


class GitDocAgent:
    """AI Agent for generating documentation from Git repositories."""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the Git Documentation Agent.
        
        Args:
            api_key: Gemini API key. If not provided, loads from .env file.
        """
        # Load environment variables
        load_dotenv()
        
        # Get API key
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        if not self.api_key:
            raise ValueError(
                "GEMINI_API_KEY not found. Please set it in .env file or pass it as parameter."
            )
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Try to get the first available model that supports content generation
        try:
            available_models = [m for m in genai.list_models() 
                              if 'generateContent' in m.supported_generation_methods]
            if not available_models:
                raise ValueError("No models available for content generation")
            
            model_name = available_models[0].name
            console.print(f"[dim]Using model: {model_name}[/dim]")
            self.model = genai.GenerativeModel(model_name)
        except Exception as e:
            # Fallback to common model names
            for model_name in ['gemini-1.5-flash', 'gemini-1.5-pro-latest', 'models/gemini-1.5-flash', 'models/gemini-pro']:
                try:
                    self.model = genai.GenerativeModel(model_name)
                    console.print(f"[dim]Using model: {model_name}[/dim]")
                    break
                except:
                    continue
            else:
                raise ValueError(f"Could not initialize any Gemini model. Error: {str(e)}")
        
        # Supported file extensions for code analysis
        self.code_extensions = {
            '.py', '.js', '.ts', '.jsx', '.tsx', '.java', '.cpp', '.c', '.h',
            '.hpp', '.cs', '.go', '.rs', '.rb', '.php', '.swift', '.kt',
            '.scala', '.r', '.m', '.mm', '.sh', '.bash', '.zsh', '.sql',
            '.html', '.css', '.scss', '.sass', '.less', '.vue', '.json',
            '.yaml', '.yml', '.xml', '.toml', '.ini', '.md', '.rst', '.txt'
        }
        
        # Directories to ignore
        self.ignore_dirs = {
            '.git', 'node_modules', '__pycache__', '.pytest_cache', 
            'venv', 'env', '.env', 'build', 'dist', '.idea', '.vscode',
            'target', 'bin', 'obj', 'out', '.gradle', '.next', 'coverage',
            '.nyc_output', 'logs', 'tmp', 'temp', '.cache'
        }
    
    def clone_repository(self, repo_url: str, target_dir: Optional[str] = None) -> str:
        """Clone a Git repository.
        
        Args:
            repo_url: URL of the Git repository
            target_dir: Directory to clone into. If None, uses temp directory.
            
        Returns:
            Path to the cloned repository
        """
        if target_dir is None:
            target_dir = tempfile.mkdtemp(prefix='git_doc_agent_')
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task(f"[cyan]Cloning repository from {repo_url}...", total=None)
            
            try:
                Repo.clone_from(repo_url, target_dir)
                progress.update(task, completed=True)
                console.print(f"✓ Repository cloned to: {target_dir}", style="green")
                return target_dir
            except Exception as e:
                console.print(f"✗ Error cloning repository: {str(e)}", style="red")
                raise
    
    def analyze_structure(self, repo_path: str) -> Dict:
        """Analyze the structure of the repository.
        
        Args:
            repo_path: Path to the repository
            
        Returns:
            Dictionary containing repository structure information
        """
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
        
        console.print("\n[cyan]Analyzing repository structure...[/cyan]")
        
        for item in repo_path.rglob('*'):
            # Skip ignored directories
            if any(ignored in item.parts for ignored in self.ignore_dirs):
                continue
            
            if item.is_file():
                relative_path = item.relative_to(repo_path)
                structure['files'].append(str(relative_path))
                structure['total_files'] += 1
                
                # Categorize files
                ext = item.suffix.lower()
                if ext in self.code_extensions:
                    structure['file_types'][ext] = structure['file_types'].get(ext, 0) + 1
                
                # Count lines
                try:
                    with open(item, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = len(f.readlines())
                        structure['total_lines'] += lines
                except:
                    pass
                
                # Identify important files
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
            
            elif item.is_dir():
                relative_path = item.relative_to(repo_path)
                if relative_path.name not in self.ignore_dirs:
                    structure['directories'].append(str(relative_path))
        
        console.print(f"✓ Found {structure['total_files']} files in repository", style="green")
        return structure
    
    def read_important_files(self, repo_path: str, structure: Dict, max_files: int = 20) -> str:
        """Read contents of important files for analysis.
        
        Args:
            repo_path: Path to the repository
            structure: Repository structure information
            max_files: Maximum number of files to read
            
        Returns:
            Concatenated contents of important files
        """
        repo_path = Path(repo_path)
        contents = []
        files_to_read = []
        
        # Prioritize important files
        files_to_read.extend(structure['main_files'])
        files_to_read.extend(structure['config_files'])
        files_to_read.extend(structure['documentation_files'])
        
        # Add some regular code files
        for file_path in structure['files'][:max_files]:
            if file_path not in files_to_read:
                ext = Path(file_path).suffix
                if ext in self.code_extensions:
                    files_to_read.append(file_path)
            
            if len(files_to_read) >= max_files:
                break
        
        console.print(f"\n[cyan]Reading {len(files_to_read)} important files...[/cyan]")
        
        for file_path in files_to_read:
            full_path = repo_path / file_path
            try:
                with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    # Limit file size to prevent token overflow
                    if len(content) > 10000:
                        content = content[:10000] + "\n... (truncated)"
                    
                    contents.append(f"\n## File: {file_path}\n```\n{content}\n```\n")
            except Exception as e:
                console.print(f"⚠ Could not read {file_path}: {str(e)}", style="yellow")
        
        return "\n".join(contents)
    
    def generate_documentation(self, repo_url: str, structure: Dict, file_contents: str) -> str:
        """Generate comprehensive documentation using Gemini.
        
        Args:
            repo_url: URL of the Git repository
            structure: Repository structure information
            file_contents: Contents of important files
            
        Returns:
            Generated documentation as markdown
        """
        console.print("\n[cyan]Generating documentation with Gemini AI...[/cyan]")
        
        # Create the prompt
        prompt = f"""
You are an expert software documentation writer. Analyze the following Git repository and create 
comprehensive documentation.

Repository URL: {repo_url}

Repository Structure:
- Total Files: {structure['total_files']}
- Total Lines of Code: {structure['total_lines']}
- File Types: {structure['file_types']}
- Main Files: {structure['main_files']}
- Config Files: {structure['config_files']}

Key Files Content:
{file_contents}

Please generate a comprehensive documentation in Markdown format with the following sections:

# Repository Documentation

## Overview
Provide a high-level overview of what this repository does, its purpose, and main goals.

## Project Structure
Describe the overall structure of the project, including main directories and their purposes.

## Flow and Architecture
Explain the overall flow of the application, how different components interact, and the architecture pattern used.

## Installation and Setup
Provide clear instructions on how to install dependencies and set up the project.

## Usage
Explain how to use the project with clear examples. Include:
- How to run the application
- Basic commands
- Configuration options

## Use Cases
Describe the main use cases and scenarios where this project would be useful.

## Important Functions and Components
List and explain the most important functions, classes, or components in the codebase. Include:
- Function/Class name
- Purpose and functionality
- Key parameters and return values
- Location in the codebase

## Code Examples
Provide practical code examples showing how to use key features of the project.

## API Documentation (if applicable)
If this is an API or library, document the main endpoints or public interfaces.

## Dependencies
List and explain the main dependencies and why they are used.

## Contributing
If there are contribution guidelines or information about how to contribute.

## Additional Notes
Any other important information about the project.

Generate this documentation based on your analysis of the code. Be specific, clear, and provide 
actionable information. Use code blocks where appropriate and maintain a professional tone.
"""
        
        try:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console
            ) as progress:
                task = progress.add_task("[cyan]Waiting for Gemini AI response...", total=None)
                
                response = self.model.generate_content(prompt)
                progress.update(task, completed=True)
                
                console.print("✓ Documentation generated successfully", style="green")
                return response.text
                
        except Exception as e:
            console.print(f"✗ Error generating documentation: {str(e)}", style="red")
            raise
    
    def save_documentation(self, documentation: str, output_path: str):
        """Save the generated documentation to a file.
        
        Args:
            documentation: Generated documentation content
            output_path: Path where to save the documentation
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(documentation)
        
        console.print(f"\n✓ Documentation saved to: {output_path}", style="green bold")
    
    def process_repository(self, repo_url: str, output_path: Optional[str] = None, 
                          keep_clone: bool = False) -> str:
        """Process a Git repository and generate documentation.
        
        Args:
            repo_url: URL of the Git repository
            output_path: Path to save the documentation. If None, uses auto-generated name.
            keep_clone: Whether to keep the cloned repository after processing
            
        Returns:
            Path to the generated documentation file
        """
        console.print(Panel.fit(
            "[bold cyan]Git Repository Documentation Agent[/bold cyan]\n"
            f"Repository: {repo_url}",
            border_style="cyan"
        ))
        
        temp_dir = None
        try:
            # Clone repository
            temp_dir = self.clone_repository(repo_url)
            
            # Analyze structure
            structure = self.analyze_structure(temp_dir)
            
            # Read important files
            file_contents = self.read_important_files(temp_dir, structure)
            
            # Generate documentation
            documentation = self.generate_documentation(repo_url, structure, file_contents)
            
            # Determine output path
            if output_path is None:
                repo_name = repo_url.rstrip('/').split('/')[-1].replace('.git', '')
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                output_path = f"{repo_name}_documentation_{timestamp}.md"
            
            # Save documentation
            self.save_documentation(documentation, output_path)
            
            # Display preview
            console.print("\n[bold green]Documentation Preview:[/bold green]")
            preview = documentation[:500] + "..." if len(documentation) > 500 else documentation
            console.print(Panel(preview, border_style="green"))
            
            return output_path
            
        finally:
            # Cleanup
            if temp_dir and not keep_clone:
                try:
                    shutil.rmtree(temp_dir)
                    console.print(f"\n✓ Cleaned up temporary files", style="dim")
                except:
                    pass


def main():
    """Main entry point for the CLI."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Generate comprehensive documentation for Git repositories using AI'
    )
    parser.add_argument(
        'repo_url',
        help='URL of the Git repository to analyze'
    )
    parser.add_argument(
        '-o', '--output',
        help='Output path for the documentation file (default: auto-generated)',
        default=None
    )
    parser.add_argument(
        '-k', '--keep-clone',
        help='Keep the cloned repository after processing',
        action='store_true'
    )
    parser.add_argument(
        '--api-key',
        help='Gemini API key (if not in .env file)',
        default=None
    )
    
    args = parser.parse_args()
    
    try:
        # Initialize agent
        agent = GitDocAgent(api_key=args.api_key)
        
        # Process repository
        output_file = agent.process_repository(
            repo_url=args.repo_url,
            output_path=args.output,
            keep_clone=args.keep_clone
        )
        
        console.print(f"\n[bold green]✨ Success![/bold green] Documentation saved to: {output_file}")
        
    except Exception as e:
        console.print(f"\n[bold red]❌ Error:[/bold red] {str(e)}", style="red")
        sys.exit(1)


if __name__ == "__main__":
    main()


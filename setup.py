"""
Setup script for Git Documentation Agent

This script helps you set up the environment for the Git Documentation Agent.
"""

import os
import sys
import subprocess
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm

console = Console()


def check_python_version():
    """Check if Python version is 3.8 or higher."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        console.print("[red]❌ Python 3.8 or higher is required![/red]")
        console.print(f"Current version: {sys.version}")
        return False
    console.print(f"[green]✓[/green] Python {version.major}.{version.minor}.{version.micro}")
    return True


def check_git_installed():
    """Check if git is installed."""
    try:
        subprocess.run(['git', '--version'], capture_output=True, check=True)
        console.print("[green]✓[/green] Git is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        console.print("[red]❌ Git is not installed![/red]")
        console.print("Please install Git from: https://git-scm.com/downloads")
        return False


def install_dependencies():
    """Install required Python packages."""
    console.print("\n[cyan]Installing dependencies...[/cyan]")
    
    try:
        subprocess.run(
            [sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'],
            check=True
        )
        console.print("[green]✓[/green] Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        console.print("[red]❌ Failed to install dependencies![/red]")
        return False


def setup_env_file():
    """Set up the .env file with API key."""
    env_file = Path('.env')
    
    if env_file.exists():
        console.print("\n[yellow]⚠[/yellow] .env file already exists")
        if not Confirm.ask("Do you want to overwrite it?", default=False):
            return True
    
    console.print("\n[cyan]Setting up your Gemini API key...[/cyan]")
    console.print("\nTo get your API key:")
    console.print("1. Visit: https://makersuite.google.com/app/apikey")
    console.print("2. Sign in with your Google account")
    console.print("3. Click 'Get API Key' to generate a new key")
    
    api_key = Prompt.ask("\nEnter your Gemini API key", password=True)
    
    if not api_key or api_key.strip() == '':
        console.print("[red]❌ API key cannot be empty![/red]")
        return False
    
    with open(env_file, 'w') as f:
        f.write(f"GEMINI_API_KEY={api_key.strip()}\n")
    
    console.print("[green]✓[/green] .env file created successfully")
    return True


def test_installation():
    """Test if the installation is working."""
    console.print("\n[cyan]Testing installation...[/cyan]")
    
    try:
        # Try to import the required modules
        import google.generativeai
        import git
        from dotenv import load_dotenv
        
        console.print("[green]✓[/green] All modules imported successfully")
        
        # Check if API key is set
        load_dotenv()
        api_key = os.getenv('GEMINI_API_KEY')
        
        if api_key:
            console.print("[green]✓[/green] API key found in environment")
        else:
            console.print("[yellow]⚠[/yellow] API key not found in .env file")
            return False
        
        return True
        
    except ImportError as e:
        console.print(f"[red]❌ Import error: {str(e)}[/red]")
        return False


def create_output_directory():
    """Create a directory for storing generated documentation."""
    output_dir = Path('generated_docs')
    
    if not output_dir.exists():
        output_dir.mkdir()
        console.print(f"[green]✓[/green] Created output directory: {output_dir}")
    
    return True


def main():
    """Main setup function."""
    console.print(Panel.fit(
        "[bold cyan]Git Documentation Agent - Setup[/bold cyan]\n"
        "Let's get you set up!",
        border_style="cyan"
    ))
    
    # Check prerequisites
    console.print("\n[bold]Checking prerequisites...[/bold]")
    
    if not check_python_version():
        sys.exit(1)
    
    if not check_git_installed():
        sys.exit(1)
    
    # Install dependencies
    if Confirm.ask("\nInstall Python dependencies?", default=True):
        if not install_dependencies():
            sys.exit(1)
    
    # Setup environment
    if Confirm.ask("\nSet up your Gemini API key?", default=True):
        if not setup_env_file():
            sys.exit(1)
    
    # Create output directory
    create_output_directory()
    
    # Test installation
    if test_installation():
        console.print("\n[bold green]✨ Setup completed successfully![/bold green]")
        console.print("\n[cyan]Next steps:[/cyan]")
        console.print("1. Run: python git_doc_agent.py https://github.com/username/repo")
        console.print("2. Check the generated documentation file")
        console.print("3. Read QUICKSTART.md for more examples")
        
        # Ask if they want to run a test
        if Confirm.ask("\nWould you like to run a test with a sample repository?", default=False):
            console.print("\n[cyan]Running test with Flask repository...[/cyan]")
            try:
                subprocess.run([
                    sys.executable,
                    'git_doc_agent.py',
                    'https://github.com/pallets/flask',
                    '-o',
                    'generated_docs/test_flask.md'
                ])
            except Exception as e:
                console.print(f"[red]Test failed: {str(e)}[/red]")
    else:
        console.print("\n[bold red]❌ Setup incomplete![/bold red]")
        console.print("Please fix the errors and run setup again.")
        sys.exit(1)


if __name__ == "__main__":
    main()


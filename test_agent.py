"""
Test script for Git Documentation Agent

This script performs basic tests to ensure the agent is working correctly.
"""

import os
import sys
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def test_imports():
    """Test if all required modules can be imported."""
    console.print("\n[bold]Test 1: Checking imports...[/bold]")
    
    required_modules = [
        ('google.generativeai', 'Google Generative AI'),
        ('dotenv', 'Python Dotenv'),
        ('git', 'GitPython'),
        ('rich', 'Rich'),
    ]
    
    all_passed = True
    for module_name, display_name in required_modules:
        try:
            __import__(module_name)
            console.print(f"  [green]✓[/green] {display_name}")
        except ImportError:
            console.print(f"  [red]✗[/red] {display_name} - NOT FOUND")
            all_passed = False
    
    return all_passed


def test_env_file():
    """Test if .env file exists and has API key."""
    console.print("\n[bold]Test 2: Checking .env file...[/bold]")
    
    env_file = Path('.env')
    
    if not env_file.exists():
        console.print("  [red]✗[/red] .env file not found")
        console.print("  [yellow]→[/yellow] Run: cp env_template.txt .env")
        console.print("  [yellow]→[/yellow] Then add your GEMINI_API_KEY")
        return False
    
    console.print("  [green]✓[/green] .env file exists")
    
    # Load and check API key
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key or api_key == 'your_gemini_api_key_here':
        console.print("  [red]✗[/red] GEMINI_API_KEY not set or using default")
        console.print("  [yellow]→[/yellow] Edit .env and add your actual API key")
        return False
    
    console.print("  [green]✓[/green] GEMINI_API_KEY is set")
    return True


def test_git_installation():
    """Test if git is installed."""
    console.print("\n[bold]Test 3: Checking Git installation...[/bold]")
    
    import subprocess
    
    try:
        result = subprocess.run(
            ['git', '--version'],
            capture_output=True,
            text=True,
            check=True
        )
        version = result.stdout.strip()
        console.print(f"  [green]✓[/green] {version}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        console.print("  [red]✗[/red] Git not found")
        console.print("  [yellow]→[/yellow] Install from: https://git-scm.com/downloads")
        return False


def test_agent_class():
    """Test if GitDocAgent class can be instantiated."""
    console.print("\n[bold]Test 4: Testing GitDocAgent class...[/bold]")
    
    try:
        from git_doc_agent import GitDocAgent
        console.print("  [green]✓[/green] GitDocAgent imported successfully")
        
        # Try to instantiate (will fail if no API key, but that's ok)
        try:
            agent = GitDocAgent()
            console.print("  [green]✓[/green] GitDocAgent instantiated successfully")
            
            # Check methods exist
            methods = ['clone_repository', 'analyze_structure', 'generate_documentation', 'process_repository']
            for method in methods:
                if hasattr(agent, method):
                    console.print(f"  [green]✓[/green] Method '{method}' exists")
                else:
                    console.print(f"  [red]✗[/red] Method '{method}' missing")
                    return False
            
            return True
            
        except ValueError as e:
            if "GEMINI_API_KEY" in str(e):
                console.print("  [yellow]⚠[/yellow] Agent needs valid API key to run")
                return True  # This is expected if API key is not set
            raise
            
    except Exception as e:
        console.print(f"  [red]✗[/red] Error: {str(e)}")
        return False


def test_file_structure():
    """Test if all required files exist."""
    console.print("\n[bold]Test 5: Checking file structure...[/bold]")
    
    required_files = [
        'git_doc_agent.py',
        'requirements.txt',
        'README.md',
        'QUICKSTART.md',
        'setup.py',
        'example_usage.py',
        'env_template.txt',
        '.gitignore'
    ]
    
    all_exist = True
    for filename in required_files:
        if Path(filename).exists():
            console.print(f"  [green]✓[/green] {filename}")
        else:
            console.print(f"  [red]✗[/red] {filename} - MISSING")
            all_exist = False
    
    return all_exist


def display_summary(results):
    """Display test results summary."""
    console.print("\n" + "="*50)
    
    table = Table(title="Test Results Summary", show_header=True, header_style="bold magenta")
    table.add_column("Test", style="cyan")
    table.add_column("Status", justify="center")
    
    for test_name, passed in results.items():
        status = "[green]✓ PASSED[/green]" if passed else "[red]✗ FAILED[/red]"
        table.add_row(test_name, status)
    
    console.print(table)
    
    # Overall result
    all_passed = all(results.values())
    
    if all_passed:
        console.print("\n[bold green]✨ All tests passed! You're ready to go![/bold green]")
        console.print("\n[cyan]Try running:[/cyan]")
        console.print("python git_doc_agent.py https://github.com/pallets/flask")
    else:
        console.print("\n[bold yellow]⚠ Some tests failed. Please fix the issues above.[/bold yellow]")
        console.print("\n[cyan]Quick fixes:[/cyan]")
        console.print("• Missing modules: pip install -r requirements.txt")
        console.print("• Missing .env: cp env_template.txt .env (then edit)")
        console.print("• Missing Git: https://git-scm.com/downloads")


def main():
    """Run all tests."""
    console.print(Panel.fit(
        "[bold cyan]Git Documentation Agent - Test Suite[/bold cyan]\n"
        "Running tests to verify installation...",
        border_style="cyan"
    ))
    
    results = {
        "Module Imports": test_imports(),
        "Environment File": test_env_file(),
        "Git Installation": test_git_installation(),
        "Agent Class": test_agent_class(),
        "File Structure": test_file_structure(),
    }
    
    display_summary(results)
    
    # Return exit code
    sys.exit(0 if all(results.values()) else 1)


if __name__ == "__main__":
    main()


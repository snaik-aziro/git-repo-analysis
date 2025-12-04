"""
Example usage of the Git Documentation Agent

This script demonstrates how to use the GitDocAgent class programmatically.
"""

from git_doc_agent import GitDocAgent
from rich.console import Console
from rich.panel import Panel

console = Console()


def example_1_basic_usage():
    """Example 1: Basic usage with a public repository."""
    console.print("\n[bold cyan]Example 1: Basic Usage[/bold cyan]\n")
    
    # Initialize the agent
    agent = GitDocAgent()
    
    # Process a repository
    output_file = agent.process_repository(
        repo_url='https://github.com/pallets/flask'
    )
    
    console.print(f"✓ Documentation saved to: {output_file}")


def example_2_custom_output():
    """Example 2: Specify custom output path."""
    console.print("\n[bold cyan]Example 2: Custom Output Path[/bold cyan]\n")
    
    agent = GitDocAgent()
    
    output_file = agent.process_repository(
        repo_url='https://github.com/fastapi/fastapi',
        output_path='docs/fastapi_documentation.md'
    )
    
    console.print(f"✓ Documentation saved to: {output_file}")


def example_3_keep_clone():
    """Example 3: Keep the cloned repository for further inspection."""
    console.print("\n[bold cyan]Example 3: Keep Cloned Repository[/bold cyan]\n")
    
    agent = GitDocAgent()
    
    output_file = agent.process_repository(
        repo_url='https://github.com/django/django',
        output_path='django_docs.md',
        keep_clone=True
    )
    
    console.print(f"✓ Documentation saved to: {output_file}")
    console.print("✓ Cloned repository kept for inspection")


def example_4_custom_api_key():
    """Example 4: Use a specific API key."""
    console.print("\n[bold cyan]Example 4: Custom API Key[/bold cyan]\n")
    
    # You can pass the API key directly instead of using .env
    api_key = "your_api_key_here"  # Replace with actual key
    agent = GitDocAgent(api_key=api_key)
    
    output_file = agent.process_repository(
        repo_url='https://github.com/requests/requests'
    )
    
    console.print(f"✓ Documentation saved to: {output_file}")


def example_5_batch_processing():
    """Example 5: Process multiple repositories."""
    console.print("\n[bold cyan]Example 5: Batch Processing[/bold cyan]\n")
    
    agent = GitDocAgent()
    
    repositories = [
        'https://github.com/psf/requests',
        'https://github.com/boto/boto3',
        'https://github.com/pandas-dev/pandas'
    ]
    
    for repo_url in repositories:
        try:
            repo_name = repo_url.split('/')[-1]
            output_file = agent.process_repository(
                repo_url=repo_url,
                output_path=f'docs/{repo_name}_docs.md'
            )
            console.print(f"✓ {repo_name}: {output_file}", style="green")
        except Exception as e:
            console.print(f"✗ {repo_url}: {str(e)}", style="red")


if __name__ == "__main__":
    console.print(Panel.fit(
        "[bold]Git Documentation Agent - Usage Examples[/bold]\n"
        "Demonstrating different ways to use the agent",
        border_style="blue"
    ))
    
    # Uncomment the example you want to run
    # example_1_basic_usage()
    # example_2_custom_output()
    # example_3_keep_clone()
    # example_4_custom_api_key()
    # example_5_batch_processing()
    
    console.print("\n[yellow]Uncomment the example you want to run in the script[/yellow]")


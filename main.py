#!/usr/bin/env python3
"""
Autonomous Scientific Discovery Platform
=========================================
AI-powered system for hypothesis generation, experiment design, 
and scientific method iteration using Llama.

Author: Pranay M.
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt

console = Console()

MODULES = {
    1: ("Hypothesis Generator", "modules.hypothesis_generator"),
    2: ("Literature Review Engine", "modules.literature_review"),
    3: ("Experiment Designer", "modules.experiment_designer"),
    4: ("Data Analysis Assistant", "modules.data_analysis"),
    5: ("Results Interpreter", "modules.results_interpreter"),
    6: ("Theory Synthesizer", "modules.theory_synthesizer"),
    7: ("Research Gap Finder", "modules.gap_finder"),
    8: ("Methodology Validator", "modules.methodology_validator"),
    9: ("Scientific Writing Assistant", "modules.writing_assistant"),
    10: ("Discovery Pipeline Manager", "modules.pipeline_manager"),
}

def show_banner():
    banner = """
╔═══════════════════════════════════════════════════════════════════╗
║     🔬 AUTONOMOUS SCIENTIFIC DISCOVERY PLATFORM                   ║
║     Powered by Llama AI                                           ║
║     Author: Pranay M.                                             ║
╚═══════════════════════════════════════════════════════════════════╝
    """
    console.print(Panel(banner, style="bold cyan"))

def show_menu():
    table = Table(title="🧪 Scientific Discovery Modules", show_header=True)
    table.add_column("#", style="cyan", width=4)
    table.add_column("Module", style="green")
    table.add_column("Description", style="yellow")
    
    descriptions = [
        "Generate novel hypotheses from observations",
        "Analyze and synthesize research literature",
        "Design rigorous experiments and protocols",
        "Statistical analysis and data interpretation",
        "Interpret experimental results scientifically",
        "Synthesize findings into theoretical frameworks",
        "Identify gaps and opportunities in research",
        "Validate methodology and experimental design",
        "Generate scientific papers and reports",
        "Manage full discovery pipeline iterations",
    ]
    
    for i, (name, _) in MODULES.items():
        table.add_row(str(i), name, descriptions[i-1])
    
    console.print(table)
    console.print("\n[dim]Enter 0 to exit[/dim]")

def main():
    show_banner()
    
    while True:
        show_menu()
        
        try:
            choice = IntPrompt.ask("\n[bold cyan]Select module[/bold cyan]", default=0)
            
            if choice == 0:
                console.print("\n[green]Discovery session ended. Keep exploring![/green]")
                break
            
            if choice in MODULES:
                module_name, module_path = MODULES[choice]
                console.print(f"\n[bold green]Initializing {module_name}...[/bold green]\n")
                
                try:
                    module = __import__(module_path, fromlist=['run'])
                    module.run()
                except ImportError as e:
                    console.print(f"[red]Module error: {e}[/red]")
                except Exception as e:
                    console.print(f"[red]Error: {e}[/red]")
            else:
                console.print("[red]Invalid selection.[/red]")
                
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
            break

if __name__ == "__main__":
    main()

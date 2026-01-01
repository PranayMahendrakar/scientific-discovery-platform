"""Module 7: Research Gap Finder - Identify gaps and opportunities in research."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a research strategist expert at identifying research gaps and opportunities."""

def run():
    console.print("[bold cyan]🕳️ Research Gap Finder[/bold cyan]")
    console.print("[dim]Identify gaps and opportunities in research[/dim]\n")
    
    field = Prompt.ask("[green]Research field[/green]")
    console.print("\n[yellow]Describe current state of research:[/yellow]")
    current_state = get_multiline_input()
    
    prompt = f"""Identify research gaps in this field:

Field: {field}
Current State: {current_state}

Gap Analysis:
1. 🗺️ KNOWLEDGE MAP
   - What we know well
   - What we know partially
   - What we don't know

2. 🕳️ IDENTIFIED GAPS
   Gap 1: [Description]
   - Importance: High/Medium/Low
   - Feasibility: Easy/Moderate/Difficult
   - Impact potential
   
   Gap 2: [Description]
   - Importance/Feasibility/Impact

3. 📊 GAP PRIORITY MATRIX
   | Gap | Importance | Feasibility | Priority |
   |-----|------------|-------------|----------|

4. 🔬 RESEARCH OPPORTUNITIES
   - High-impact questions
   - Low-hanging fruit
   - Blue ocean areas

5. 🛠️ METHODOLOGICAL GAPS
   - Missing methods
   - Measurement needs
   - Analytical tools

6. 🤝 COLLABORATION OPPORTUNITIES
   - Cross-disciplinary needs
   - Required expertise

7. 📋 RECOMMENDED AGENDA
   - Top 3 priorities
   - Proposed timeline
   - Resource requirements"""

    console.print("\n[yellow]Finding research gaps...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🕳️ Research Gaps Identified", result, "red")

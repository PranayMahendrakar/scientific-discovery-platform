"""Module 9: Scientific Writing Assistant - Generate scientific papers and reports."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a scientific writing expert specializing in academic publication standards."""

def run():
    console.print("[bold cyan]📝 Scientific Writing Assistant[/bold cyan]")
    console.print("[dim]Generate scientific papers and reports[/dim]\n")
    
    section = Prompt.ask("[green]Section to write[/green]",
                        choices=["abstract", "introduction", "methods", "results", "discussion", "full-paper"],
                        default="abstract")
    
    console.print("\n[yellow]Enter research information:[/yellow]")
    research_info = get_multiline_input()
    
    if section == "abstract":
        prompt = f"""Write a scientific abstract:

Research: {research_info}

Abstract (250 words):
**Background:** [1-2 sentences on context]
**Objective:** [Research question]
**Methods:** [Brief methodology]
**Results:** [Key findings]
**Conclusions:** [Main takeaway and implications]

Keywords: [5-6 relevant terms]"""

    elif section == "introduction":
        prompt = f"""Write an introduction section:

Research: {research_info}

Introduction:
1. Opening hook - broad context
2. Background - field overview
3. Gap identification - what's missing
4. Research question/hypothesis
5. Significance - why this matters
6. Overview of approach"""

    elif section == "methods":
        prompt = f"""Write a methods section:

Research: {research_info}

Methods:
**Participants/Subjects**
- Description, N, selection

**Materials/Apparatus**
- Equipment, instruments

**Procedure**
- Step-by-step protocol

**Data Analysis**
- Statistical methods
- Software used"""

    elif section == "results":
        prompt = f"""Write a results section:

Research: {research_info}

Results:
- Descriptive statistics
- Primary analyses
- Secondary analyses
- Tables/figures descriptions

(Write objectively, no interpretation)"""

    elif section == "discussion":
        prompt = f"""Write a discussion section:

Research: {research_info}

Discussion:
1. Summary of findings
2. Interpretation
3. Comparison to literature
4. Theoretical implications
5. Practical implications
6. Limitations
7. Future directions
8. Conclusions"""

    else:  # full-paper
        prompt = f"""Outline a full scientific paper:

Research: {research_info}

Paper Outline:
**Title:** [Informative title]
**Abstract:** [Structure]
**Introduction:** [Key points]
**Methods:** [Sections needed]
**Results:** [Findings to report]
**Discussion:** [Points to address]
**References:** [Key citations]"""

    console.print("\n[yellow]Generating scientific writing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📝 Scientific Writing", result, "blue")

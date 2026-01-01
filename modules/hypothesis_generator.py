"""Module 1: Hypothesis Generator - Generate novel scientific hypotheses."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at generating scientific hypotheses. Your approach:
1. Analyze observations for patterns
2. Connect to existing theoretical frameworks
3. Identify gaps in current understanding
4. Generate falsifiable predictions
5. Propose testable experiments

Always ensure hypotheses are: Specific, Measurable, Achievable, Relevant, Time-bound (SMART)."""

def run():
    console.print("[bold cyan]💡 Hypothesis Generator[/bold cyan]")
    console.print("[dim]Generate novel scientific hypotheses from observations[/dim]\n")
    
    mode = Prompt.ask(
        "[green]Generation mode[/green]",
        choices=["from-observation", "gap-based", "cross-domain", "refinement"],
        default="from-observation"
    )
    
    field = Prompt.ask("[green]Scientific field[/green]",
                      choices=["physics", "chemistry", "biology", "psychology", "computer-science", "interdisciplinary"],
                      default="biology")
    
    if mode == "from-observation":
        console.print("\n[yellow]Describe your observations:[/yellow]")
        observations = get_multiline_input()
        
        prompt = f"""Generate hypotheses from these observations:

Field: {field}
Observations: {observations}

Provide:
1. 🔍 OBSERVATION ANALYSIS
   - Key patterns identified
   - Anomalies or unexpected findings
   - Correlations detected

2. 💡 HYPOTHESIS GENERATION
   Generate 3-5 hypotheses:
   
   **Hypothesis 1:** [Statement]
   - Independent Variable:
   - Dependent Variable:
   - Predicted Relationship:
   - Null Hypothesis:
   - Falsifiability: How could this be disproven?
   
   (Repeat for each hypothesis)

3. 🎯 HYPOTHESIS RANKING
   | # | Hypothesis | Novelty | Testability | Impact | Priority |
   |---|------------|---------|-------------|--------|----------|

4. 🔬 PROPOSED EXPERIMENTS
   For top hypothesis:
   - Experimental approach
   - Required resources
   - Expected timeline
   - Success criteria

5. 📚 THEORETICAL FRAMEWORK
   - Existing theories supporting/contradicting
   - How this advances the field"""

    elif mode == "gap-based":
        console.print("\n[yellow]Describe the current state of knowledge:[/yellow]")
        current_knowledge = get_multiline_input()
        
        prompt = f"""Generate hypotheses to fill knowledge gaps:

Field: {field}
Current Knowledge: {current_knowledge}

Analysis:
1. 📊 KNOWLEDGE MAP
   - What we know (established facts)
   - What we don't know (gaps)
   - Conflicting findings

2. 🕳️ GAP IDENTIFICATION
   - Critical gaps in understanding
   - Why these gaps exist
   - Importance of filling them

3. 💡 GAP-FILLING HYPOTHESES
   For each gap:
   - Hypothesis statement
   - How it addresses the gap
   - Predicted findings
   - Alternative explanations

4. 🔗 CONNECTING HYPOTHESES
   - How hypotheses relate to each other
   - Potential unifying theory

5. 🧪 RESEARCH AGENDA
   - Priority order for investigation
   - Resource requirements
   - Collaborative opportunities"""

    elif mode == "cross-domain":
        domain1 = Prompt.ask("[green]First domain[/green]")
        domain2 = Prompt.ask("[green]Second domain[/green]")
        
        prompt = f"""Generate cross-domain hypotheses:

Domain 1: {domain1}
Domain 2: {domain2}
Primary Field: {field}

Cross-Domain Analysis:
1. 🔗 DOMAIN PARALLELS
   - Similar phenomena in both domains
   - Analogous mechanisms
   - Shared principles

2. 💡 TRANSFER HYPOTHESES
   Generate hypotheses applying principles from one domain to another:
   
   **Hypothesis 1:** [Cross-domain statement]
   - Principle from {domain1}:
   - Application to {domain2}:
   - Novel prediction:
   
3. 🌉 BRIDGING CONCEPTS
   - Concepts that span both domains
   - Potential new theoretical framework

4. ⚠️ LIMITATIONS
   - Where analogy may break down
   - Domain-specific constraints

5. 🔬 INTERDISCIPLINARY EXPERIMENTS
   - Methods combining both domains
   - Required expertise"""

    else:  # refinement
        console.print("\n[yellow]Enter existing hypothesis to refine:[/yellow]")
        hypothesis = get_multiline_input()
        
        prompt = f"""Refine and strengthen this hypothesis:

Field: {field}
Original Hypothesis: {hypothesis}

Refinement Analysis:
1. 📋 CURRENT ASSESSMENT
   - Strengths of original
   - Weaknesses identified
   - Ambiguities

2. 🔧 REFINED HYPOTHESES
   - Version 2.0 (more specific)
   - Version 2.1 (more testable)
   - Version 2.2 (broader scope)

3. 📊 COMPARISON TABLE
   | Aspect | Original | Refined | Improvement |
   |--------|----------|---------|-------------|

4. 🎯 OPERATIONALIZATION
   - Precise variable definitions
   - Measurement methods
   - Control variables

5. 🧪 ENHANCED EXPERIMENT DESIGN
   - Stronger methodology
   - Better controls
   - Higher statistical power"""

    console.print("\n[yellow]Generating hypotheses...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("💡 Generated Hypotheses", result, "cyan")

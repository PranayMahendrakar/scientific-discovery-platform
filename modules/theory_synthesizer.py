"""Module 6: Theory Synthesizer - Synthesize findings into theoretical frameworks."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a theoretical scientist specializing in theory development and synthesis.
Your expertise includes:
1. Identifying patterns across diverse findings
2. Building explanatory frameworks
3. Generating theoretical predictions
4. Connecting disparate research areas
5. Evaluating theory quality and scope"""

def run():
    console.print("[bold cyan]🧠 Theory Synthesizer[/bold cyan]")
    console.print("[dim]Synthesize findings into theoretical frameworks[/dim]\n")
    
    mode = Prompt.ask("[green]Synthesis mode[/green]",
                     choices=["build-theory", "integrate-findings", "compare-theories", "extend-theory"],
                     default="integrate-findings")
    
    field = Prompt.ask("[green]Scientific field[/green]")
    
    if mode == "build-theory":
        console.print("\n[yellow]Enter observations and findings to theorize:[/yellow]")
        findings = get_multiline_input()
        
        prompt = f"""Build a theoretical framework:

Field: {field}
Findings: {findings}

Theory Development:
1. 📚 FOUNDATIONAL CONCEPTS
   - Core constructs
   - Definitions
   - Relationships

2. 🏗️ THEORETICAL FRAMEWORK
   Name: [Theory Name]
   
   Core Propositions:
   P1: If X, then Y
   P2: Z moderates the X-Y relationship
   P3: ...

3. 🔗 MECHANISM EXPLANATION
   - How the theory works
   - Causal pathways
   - Mediating processes

4. 🎯 SCOPE CONDITIONS
   - When theory applies
   - Boundary conditions
   - Limitations

5. 🔮 PREDICTIONS
   - Testable predictions
   - Novel implications
   - Falsification criteria

6. 📊 COMPARISON TO EXISTING THEORIES
   - Similar theories
   - Key differences
   - Advantages

7. 🧪 EMPIRICAL TESTS
   - Crucial experiments
   - Critical tests
   - Supporting evidence needed"""

    elif mode == "integrate-findings":
        console.print("\n[yellow]Enter multiple findings to integrate:[/yellow]")
        findings = get_multiline_input()
        
        prompt = f"""Integrate these findings into a unified framework:

Field: {field}
Findings: {findings}

Integration Analysis:
1. 🧩 PATTERN IDENTIFICATION
   - Common themes
   - Consistent findings
   - Contradictions

2. 🔗 CONNECTIONS
   - How findings relate
   - Underlying mechanisms
   - Shared constructs

3. 🏗️ INTEGRATED FRAMEWORK
   - Unified explanation
   - Higher-order constructs
   - Organizing principles

4. ⚖️ RECONCILING CONTRADICTIONS
   - Apparent conflicts
   - Resolution strategies
   - Moderating factors

5. 💡 EMERGENT INSIGHTS
   - New understanding from integration
   - Gaps revealed
   - Future directions

6. 📊 EVIDENCE MAPPING
   | Finding | Supports | Quality |
   |---------|----------|---------|"""

    elif mode == "compare-theories":
        console.print("\n[yellow]Enter theories to compare:[/yellow]")
        theories = get_multiline_input()
        
        prompt = f"""Compare and evaluate theories:

Field: {field}
Theories: {theories}

Theory Comparison:
1. 📋 THEORY SUMMARIES
   For each theory:
   - Core claims
   - Key mechanisms
   - Predictions

2. ⚖️ COMPARISON TABLE
   | Criterion | Theory A | Theory B | ... |
   |-----------|----------|----------|-----|
   | Scope     |          |          |     |
   | Precision |          |          |     |
   | Parsimony |          |          |     |
   | Empirical Support |  |          |     |

3. 🔍 CRITICAL TESTS
   - Experiments that distinguish between theories
   - Predicted differences

4. 🤝 INTEGRATION POTENTIAL
   - Can theories be combined?
   - Complementary aspects

5. 🎯 RECOMMENDATION
   - Best theory for what purpose
   - Conditions favoring each"""

    else:  # extend-theory
        console.print("\n[yellow]Enter existing theory to extend:[/yellow]")
        theory = get_multiline_input()
        
        prompt = f"""Extend this theoretical framework:

Field: {field}
Existing Theory: {theory}

Theory Extension:
1. 📋 CURRENT STATE
   - Core propositions
   - Established scope
   - Known limitations

2. 🔭 EXTENSION DIRECTIONS
   Direction 1: [Domain extension]
   - New applications
   - Modified predictions
   
   Direction 2: [Mechanism refinement]
   - Deeper mechanisms
   - Mediating processes

3. 💡 NEW PROPOSITIONS
   - Extended P1:
   - Extended P2:
   - Novel predictions

4. 🧪 TESTABLE EXTENSIONS
   - Experiments to validate
   - Expected findings

5. ⚠️ CHALLENGES
   - Potential conflicts
   - Required assumptions"""

    console.print("\n[yellow]Synthesizing theory...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🧠 Theory Synthesis", result, "yellow")

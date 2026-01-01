"""Module 5: Results Interpreter - Interpret experimental results scientifically."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert at interpreting scientific results. You understand:
1. Statistical vs practical significance
2. Causal inference limitations
3. Generalizability assessment
4. Alternative explanations
5. Implications for theory and practice"""

def run():
    console.print("[bold cyan]🔬 Results Interpreter[/bold cyan]")
    console.print("[dim]Interpret experimental results scientifically[/dim]\n")
    
    console.print("\n[yellow]Enter your experimental results:[/yellow]")
    results = get_multiline_input()
    
    hypothesis = Prompt.ask("[green]Original hypothesis[/green]")
    
    prompt = f"""Interpret these experimental results:

Hypothesis: {hypothesis}
Results: {results}

Scientific Interpretation:
1. 📊 RESULTS SUMMARY
   - Primary findings
   - Secondary findings
   - Unexpected findings

2. 🎯 HYPOTHESIS EVALUATION
   - Supported or refuted?
   - Strength of evidence
   - Confidence level

3. 🔍 ALTERNATIVE EXPLANATIONS
   - Confounding factors
   - Alternative interpretations
   - Ruling out alternatives

4. ⚖️ EFFECT ASSESSMENT
   - Statistical significance
   - Practical significance
   - Clinical/real-world relevance

5. 🌐 GENERALIZABILITY
   - To what populations?
   - To what conditions?
   - Boundary conditions

6. 🧩 THEORETICAL IMPLICATIONS
   - Supports which theories?
   - Challenges which theories?
   - New theoretical insights

7. 🔮 FUTURE DIRECTIONS
   - Follow-up experiments
   - Replications needed
   - Extensions suggested

8. ⚠️ LIMITATIONS
   - Methodological
   - Statistical
   - Interpretive"""

    console.print("\n[yellow]Interpreting results...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔬 Results Interpretation", result, "cyan")

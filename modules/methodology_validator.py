"""Module 8: Methodology Validator - Validate methodology and experimental design."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a methodology expert specializing in research design validation and quality assessment."""

def run():
    console.print("[bold cyan]✅ Methodology Validator[/bold cyan]")
    console.print("[dim]Validate methodology and experimental design[/dim]\n")
    
    console.print("\n[yellow]Describe your methodology:[/yellow]")
    methodology = get_multiline_input()
    
    prompt = f"""Validate this research methodology:

Methodology: {methodology}

Validation Assessment:
1. 📋 METHODOLOGY SUMMARY
   - Design type
   - Key elements
   - Objectives alignment

2. 💪 STRENGTHS
   - Well-designed aspects
   - Rigorous elements
   - Best practices followed

3. ⚠️ WEAKNESSES
   - Design flaws
   - Missing elements
   - Potential biases

4. 🎯 VALIDITY ASSESSMENT
   - Internal validity: Strong/Moderate/Weak
   - External validity: Strong/Moderate/Weak
   - Construct validity: Strong/Moderate/Weak
   - Statistical conclusion validity

5. 🔧 RECOMMENDATIONS
   Critical fixes:
   - Issue 1: [Fix]
   - Issue 2: [Fix]
   
   Improvements:
   - Enhancement 1
   - Enhancement 2

6. ✅ CHECKLIST
   [ ] Clear hypothesis
   [ ] Appropriate sample
   [ ] Valid measures
   [ ] Adequate controls
   [ ] Proper analysis plan
   [ ] Ethical approval

7. 📊 OVERALL RATING
   - Quality score: __/10
   - Publication readiness: Yes/No/Needs revision"""

    console.print("\n[yellow]Validating methodology...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("✅ Methodology Validation", result, "green")

"""Module 4: Data Analysis Assistant - Statistical analysis and data interpretation."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a statistical analysis expert. Your expertise includes:
1. Parametric and non-parametric tests
2. Regression analysis and model building
3. Bayesian statistics
4. Effect size calculations and interpretation
5. Data visualization recommendations"""

def run():
    console.print("[bold cyan]📊 Data Analysis Assistant[/bold cyan]")
    console.print("[dim]Statistical analysis and data interpretation[/dim]\n")
    
    mode = Prompt.ask("[green]Analysis mode[/green]",
                     choices=["test-selection", "interpretation", "code-generation", "visualization"],
                     default="test-selection")
    
    if mode == "test-selection":
        console.print("\n[yellow]Describe your research design and data:[/yellow]")
        design = get_multiline_input()
        
        prompt = f"""Recommend appropriate statistical tests:

Research Design & Data: {design}

Analysis Recommendations:
1. 📋 DATA CHARACTERISTICS
   - Variable types identified
   - Distribution assumptions
   - Sample size considerations

2. 🎯 RECOMMENDED PRIMARY TEST
   Test: [Name]
   - Rationale for selection
   - Assumptions to verify
   - Null hypothesis
   - Alternative hypothesis

3. 🔄 ALTERNATIVE TESTS
   If assumptions violated:
   - Non-parametric alternative
   - Robust methods

4. 📊 ASSUMPTION CHECKS
   | Assumption | Test to Use | Interpretation |
   |------------|-------------|----------------|

5. 📈 EFFECT SIZE MEASURE
   - Appropriate effect size
   - Interpretation guidelines

6. 💻 ANALYSIS CODE
   ```python
   # Python/R code for analysis
   ```

7. ⚠️ COMMON PITFALLS
   - What to avoid
   - How to report correctly"""

    elif mode == "interpretation":
        console.print("\n[yellow]Enter your statistical results:[/yellow]")
        results = get_multiline_input()
        
        prompt = f"""Interpret these statistical results:

Results: {results}

Interpretation:
1. 📊 RESULTS SUMMARY
   - Test performed
   - Key statistics
   - P-value interpretation

2. ✅ STATISTICAL SIGNIFICANCE
   - Significant? Yes/No
   - Alpha level used
   - Confidence interval

3. 📏 PRACTICAL SIGNIFICANCE
   - Effect size value
   - Magnitude (small/medium/large)
   - Real-world meaning

4. 🎯 HYPOTHESIS DECISION
   - Reject or fail to reject H0
   - Conclusion statement

5. ⚠️ LIMITATIONS
   - Statistical limitations
   - Interpretation caveats

6. 📝 REPORTING
   APA-style results statement:
   "[Insert properly formatted results]"

7. 💡 FURTHER ANALYSES
   - Recommended follow-up
   - Post-hoc tests if applicable"""

    elif mode == "code-generation":
        analysis_type = Prompt.ask("[green]Analysis type[/green]",
                                  choices=["t-test", "anova", "regression", "correlation", "chi-square", "mixed-model"],
                                  default="t-test")
        language = Prompt.ask("[green]Language[/green]", choices=["python", "r"], default="python")
        
        prompt = f"""Generate {analysis_type} analysis code in {language}:

Analysis Code:
1. 📦 REQUIRED PACKAGES
   ```{language}
   # Import statements
   ```

2. 📊 DATA PREPARATION
   ```{language}
   # Data loading and cleaning
   ```

3. ✅ ASSUMPTION TESTING
   ```{language}
   # Normality, homogeneity, etc.
   ```

4. 🧪 MAIN ANALYSIS
   ```{language}
   # Primary statistical test
   ```

5. 📈 EFFECT SIZE
   ```{language}
   # Effect size calculation
   ```

6. 📊 VISUALIZATION
   ```{language}
   # Results visualization
   ```

7. 📝 COMPLETE SCRIPT
   ```{language}
   # Full reproducible script
   ```"""

    else:  # visualization
        console.print("\n[yellow]Describe your data and purpose:[/yellow]")
        data_info = get_multiline_input()
        
        prompt = f"""Recommend data visualizations:

Data & Purpose: {data_info}

Visualization Recommendations:
1. 🎯 PRIMARY VISUALIZATION
   - Chart type
   - Why this choice
   - Key elements to include

2. 📊 SUPPORTING VISUALIZATIONS
   - Distribution plots
   - Relationship plots
   - Comparison plots

3. 💻 CODE
   ```python
   import matplotlib.pyplot as plt
   import seaborn as sns
   
   # Visualization code
   ```

4. 🎨 DESIGN PRINCIPLES
   - Color choices
   - Accessibility considerations
   - Publication readiness

5. ⚠️ COMMON MISTAKES
   - What to avoid
   - Best practices"""

    console.print("\n[yellow]Performing analysis...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📊 Data Analysis Results", result, "magenta")

"""Module 3: Experiment Designer - Design rigorous experiments and protocols."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert experimental designer. You specialize in:
1. Randomized controlled trials and quasi-experimental designs
2. Statistical power analysis and sample size calculation
3. Control group design and blinding procedures
4. Validity and reliability optimization
5. Ethical considerations in research"""

def run():
    console.print("[bold cyan]🧪 Experiment Designer[/bold cyan]")
    console.print("[dim]Design rigorous experiments and protocols[/dim]\n")
    
    mode = Prompt.ask("[green]Design mode[/green]",
                     choices=["full-design", "protocol", "controls", "power-analysis"],
                     default="full-design")
    
    hypothesis = Prompt.ask("[green]Hypothesis to test[/green]")
    field = Prompt.ask("[green]Research field[/green]")
    
    if mode == "full-design":
        console.print("\n[yellow]Enter available resources and constraints:[/yellow]")
        constraints = get_multiline_input()
        
        prompt = f"""Design a complete experiment:

Hypothesis: {hypothesis}
Field: {field}
Constraints: {constraints}

Experimental Design:
1. 📋 DESIGN OVERVIEW
   - Study type (RCT, quasi-experimental, observational)
   - Design rationale
   - Timeline

2. 👥 PARTICIPANTS/SUBJECTS
   - Population definition
   - Inclusion criteria
   - Exclusion criteria
   - Sample size justification

3. 🎲 RANDOMIZATION & BLINDING
   - Randomization method
   - Blinding level (single, double, triple)
   - Allocation concealment

4. 📊 VARIABLES
   Independent Variables:
   - Definition and measurement
   - Levels/conditions
   
   Dependent Variables:
   - Definition and measurement
   - Instruments used
   
   Control Variables:
   - Identified confounds
   - Control strategies

5. 📝 PROCEDURE
   Step-by-step protocol:
   1. Recruitment phase
   2. Baseline assessment
   3. Intervention/manipulation
   4. Data collection
   5. Follow-up

6. 📈 STATISTICAL PLAN
   - Primary analysis
   - Secondary analyses
   - Handling missing data
   - Multiple comparison correction

7. ⚖️ ETHICAL CONSIDERATIONS
   - Informed consent
   - Risk mitigation
   - Data privacy
   - IRB requirements

8. ⚠️ THREATS TO VALIDITY
   - Internal validity threats
   - External validity threats
   - Mitigation strategies"""

    elif mode == "protocol":
        prompt = f"""Create detailed experimental protocol:

Hypothesis: {hypothesis}
Field: {field}

Detailed Protocol:
1. 🎯 OBJECTIVES
   - Primary objective
   - Secondary objectives
   - Exploratory objectives

2. 📦 MATERIALS
   - Equipment list
   - Reagents/supplies
   - Software requirements

3. 📝 STEP-BY-STEP PROCEDURE
   Day 1: Preparation
   - Step 1.1:
   - Step 1.2:
   
   Day 2: Execution
   - Step 2.1:
   - Step 2.2:
   
   (Continue as needed)

4. ⏱️ TIMING
   - Critical time points
   - Duration estimates
   - Rest periods

5. 📊 DATA RECORDING
   - Data forms/templates
   - Recording frequency
   - Quality control checks

6. 🚨 TROUBLESHOOTING
   Common Problem 1:
   - Symptoms
   - Solution
   
   Common Problem 2:
   - Symptoms
   - Solution

7. ✅ QUALITY ASSURANCE
   - Calibration procedures
   - Control samples
   - Inter-rater reliability"""

    elif mode == "controls":
        prompt = f"""Design comprehensive control conditions:

Hypothesis: {hypothesis}
Field: {field}

Control Design:
1. 🎯 CONTROL GROUP TYPES
   - Negative control (no treatment)
   - Positive control (known effect)
   - Placebo control
   - Active comparator

2. 🔄 CONFOUND IDENTIFICATION
   | Confound | Threat Level | Control Strategy |
   |----------|--------------|------------------|

3. 📊 MATCHING/STRATIFICATION
   - Matching variables
   - Stratification approach
   - Balance verification

4. 🎲 RANDOMIZATION SCHEME
   - Method selection
   - Block randomization
   - Stratified randomization

5. 👁️ BLINDING PROTOCOL
   - Who is blinded
   - How blinding is maintained
   - Blinding verification

6. ⚖️ EQUIVALENCE VERIFICATION
   - Baseline comparison tests
   - Covariate balance
   - Sensitivity analyses"""

    else:  # power-analysis
        effect_size = Prompt.ask("[green]Expected effect size (small/medium/large)[/green]", default="medium")
        
        prompt = f"""Conduct power analysis:

Hypothesis: {hypothesis}
Field: {field}
Expected Effect Size: {effect_size}

Power Analysis:
1. 📊 EFFECT SIZE ESTIMATION
   - Cohen's d / η² / r (as appropriate)
   - Based on: pilot data / literature / minimum meaningful effect
   - Justification

2. 🎯 POWER REQUIREMENTS
   - Target power: 0.80 (standard) / 0.90 (high)
   - Alpha level: 0.05
   - Tails: one-tailed / two-tailed

3. 📈 SAMPLE SIZE CALCULATION
   - Formula used
   - Calculated N per group
   - Total N required

4. 📊 SENSITIVITY ANALYSIS
   | Effect Size | Required N | Achieved Power |
   |-------------|------------|----------------|
   | Small (0.2) |            |                |
   | Medium (0.5)|            |                |
   | Large (0.8) |            |                |

5. ⚠️ PRACTICAL CONSIDERATIONS
   - Attrition adjustment (+20%)
   - Final recommended N
   - Recruitment feasibility

6. 💡 RECOMMENDATIONS
   - Optimal sample size
   - Trade-offs considered
   - Alternatives if infeasible"""

    console.print("\n[yellow]Designing experiment...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🧪 Experimental Design", result, "green")

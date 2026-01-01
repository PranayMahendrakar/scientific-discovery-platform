"""Module 10: Discovery Pipeline Manager - Manage full discovery pipeline iterations."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a research program manager specializing in scientific discovery pipelines and iterative research cycles."""

def run():
    console.print("[bold cyan]🔄 Discovery Pipeline Manager[/bold cyan]")
    console.print("[dim]Manage full discovery pipeline iterations[/dim]\n")
    
    mode = Prompt.ask("[green]Pipeline mode[/green]",
                     choices=["new-pipeline", "iterate", "status", "optimize"],
                     default="new-pipeline")
    
    if mode == "new-pipeline":
        research_goal = Prompt.ask("[green]Research goal[/green]")
        timeline = Prompt.ask("[green]Timeline (months)[/green]", default="12")
        
        prompt = f"""Design a scientific discovery pipeline:

Goal: {research_goal}
Timeline: {timeline} months

Discovery Pipeline:
1. 📋 PHASE 1: EXPLORATION (Month 1-2)
   - Literature review
   - Gap identification
   - Hypothesis generation
   Deliverables:
   Milestones:

2. 🧪 PHASE 2: DESIGN (Month 3-4)
   - Experiment design
   - Protocol development
   - Resource acquisition
   Deliverables:
   Milestones:

3. 🔬 PHASE 3: EXECUTION (Month 5-8)
   - Data collection
   - Quality control
   - Preliminary analysis
   Deliverables:
   Milestones:

4. 📊 PHASE 4: ANALYSIS (Month 9-10)
   - Full analysis
   - Interpretation
   - Theory development
   Deliverables:
   Milestones:

5. 📝 PHASE 5: DISSEMINATION (Month 11-12)
   - Paper writing
   - Peer review
   - Publication
   Deliverables:
   Milestones:

6. 🔄 ITERATION CRITERIA
   - When to iterate
   - Decision points
   - Pivot triggers

7. 📊 SUCCESS METRICS
   - Key performance indicators
   - Quality benchmarks"""

    elif mode == "iterate":
        console.print("\n[yellow]Enter current findings and status:[/yellow]")
        current_status = get_multiline_input()
        
        prompt = f"""Plan next iteration cycle:

Current Status: {current_status}

Iteration Analysis:
1. 📊 CURRENT STATE ASSESSMENT
   - What worked
   - What didn't work
   - Key learnings

2. 🔄 ITERATION DECISION
   - Continue current path?
   - Modify hypothesis?
   - Change methodology?

3. 📋 NEXT CYCLE PLAN
   - Refined hypothesis
   - Adjusted methods
   - New experiments

4. 🎯 ITERATION GOALS
   - Specific objectives
   - Success criteria
   - Timeline

5. ⚠️ RISK MITIGATION
   - Anticipated challenges
   - Contingency plans"""

    elif mode == "status":
        console.print("\n[yellow]Enter pipeline progress details:[/yellow]")
        progress = get_multiline_input()
        
        prompt = f"""Generate pipeline status report:

Progress: {progress}

Status Report:
1. 📊 OVERALL PROGRESS
   - Phase: __
   - Completion: __%
   - On track: Yes/No

2. ✅ COMPLETED MILESTONES
   - Milestone 1: [Date]
   - Milestone 2: [Date]

3. 🎯 UPCOMING MILESTONES
   - Next milestone: [Date]
   - Required actions

4. ⚠️ RISKS & ISSUES
   - Current blockers
   - Risk mitigation

5. 📈 RECOMMENDATIONS
   - Acceleration opportunities
   - Resource needs"""

    else:  # optimize
        console.print("\n[yellow]Enter pipeline for optimization:[/yellow]")
        pipeline = get_multiline_input()
        
        prompt = f"""Optimize this discovery pipeline:

Current Pipeline: {pipeline}

Optimization Analysis:
1. 🔍 BOTTLENECK IDENTIFICATION
   - Slowest phases
   - Resource constraints

2. ⚡ EFFICIENCY IMPROVEMENTS
   - Parallelization opportunities
   - Automation potential

3. 💰 RESOURCE OPTIMIZATION
   - Cost reduction
   - Time savings

4. 🎯 QUALITY IMPROVEMENTS
   - Rigor enhancements
   - Validation additions

5. 📋 OPTIMIZED PIPELINE
   - Revised timeline
   - Improved workflow"""

    console.print("\n[yellow]Managing pipeline...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🔄 Pipeline Management", result, "cyan")

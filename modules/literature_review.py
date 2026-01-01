"""Module 2: Literature Review Engine - Analyze and synthesize research literature."""

from . import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a scientific literature review expert. Your capabilities:
1. Systematic literature analysis
2. Meta-analysis synthesis
3. Research trend identification
4. Gap and opportunity detection
5. Critical evaluation of methodology"""

def run():
    console.print("[bold cyan]📚 Literature Review Engine[/bold cyan]")
    console.print("[dim]Analyze and synthesize research literature[/dim]\n")
    
    mode = Prompt.ask("[green]Review mode[/green]",
                     choices=["topic-review", "paper-analysis", "meta-synthesis", "trend-analysis"],
                     default="topic-review")
    
    if mode == "topic-review":
        topic = Prompt.ask("[green]Research topic[/green]")
        console.print("\n[yellow]Enter key findings/papers (optional):[/yellow]")
        papers = get_multiline_input()
        
        prompt = f"""Generate a comprehensive literature review:

Topic: {topic}
Known Papers/Findings: {papers}

Literature Review:
1. 📚 INTRODUCTION
   - Background and significance
   - Scope of review
   - Research questions addressed

2. 🔍 METHODOLOGY
   - Search strategy
   - Inclusion/exclusion criteria
   - Quality assessment approach

3. 📊 THEMATIC ANALYSIS
   Theme 1: [Title]
   - Key findings
   - Supporting studies
   - Contradictions
   
   Theme 2: [Title]
   - Key findings
   - Supporting studies
   - Contradictions

4. 📈 CHRONOLOGICAL DEVELOPMENT
   - Historical progression
   - Paradigm shifts
   - Current state

5. ⚖️ CRITICAL EVALUATION
   - Methodological strengths/weaknesses
   - Conflicting findings
   - Quality of evidence

6. 🕳️ GAPS AND OPPORTUNITIES
   - Underexplored areas
   - Methodological gaps
   - Future directions

7. 📝 CONCLUSIONS
   - Key takeaways
   - Implications
   - Recommendations"""

    elif mode == "paper-analysis":
        console.print("\n[yellow]Enter paper abstract/summary to analyze:[/yellow]")
        paper = get_multiline_input()
        
        prompt = f"""Critically analyze this research paper:

Paper Content: {paper}

Critical Analysis:
1. 📋 SUMMARY
   - Research question
   - Methodology
   - Key findings
   - Conclusions

2. 💪 STRENGTHS
   - Methodological rigor
   - Novel contributions
   - Practical implications

3. ⚠️ LIMITATIONS
   - Design limitations
   - Generalizability issues
   - Potential biases

4. 🔗 CONNECTIONS
   - Related works
   - Theoretical framework fit
   - Contradicting studies

5. 🎯 SIGNIFICANCE
   - Contribution to field
   - Practical applications
   - Future research enabled

6. ❓ QUESTIONS RAISED
   - Unresolved issues
   - Follow-up studies needed"""

    else:
        console.print("\n[yellow]Enter research area for analysis:[/yellow]")
        area = get_multiline_input()
        
        prompt = f"""Analyze research trends:

Area: {area}

Trend Analysis:
1. 📈 PUBLICATION TRENDS
   - Volume over time
   - Hot topics
   - Declining areas

2. 🔬 METHODOLOGICAL EVOLUTION
   - Traditional approaches
   - Emerging methods
   - Technology impact

3. 🌐 COLLABORATION PATTERNS
   - Key research groups
   - International collaboration
   - Industry partnerships

4. 💡 EMERGING THEMES
   - New research directions
   - Paradigm shifts
   - Controversial topics

5. 🔮 FUTURE PREDICTIONS
   - Next big questions
   - Technological enablers
   - Funding priorities"""

    console.print("\n[yellow]Generating literature review...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📚 Literature Review", result, "blue")

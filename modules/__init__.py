"""Base utilities for Scientific Discovery Platform modules."""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown

console = Console()

MODEL = "llama3.2"

SCIENCE_SYSTEM_PROMPT = """You are an expert scientific research AI assistant with deep knowledge across multiple domains:
- Physics, Chemistry, Biology, and interdisciplinary sciences
- Research methodology and experimental design
- Statistical analysis and data interpretation
- Scientific writing and peer review standards
- Philosophy of science and epistemology

Your approach follows the scientific method rigorously:
1. Observation → 2. Question → 3. Hypothesis → 4. Experiment → 5. Analysis → 6. Conclusion

Always emphasize:
- Falsifiability of hypotheses
- Statistical rigor and reproducibility
- Acknowledgment of limitations and uncertainties
- Citation of relevant prior work
- Ethical considerations in research"""

def chat(prompt: str, system_prompt: str = SCIENCE_SYSTEM_PROMPT) -> str:
    """Send a prompt to Ollama and return the response."""
    try:
        response = ollama.chat(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error communicating with Ollama: {e}\nMake sure Ollama is running with: ollama serve"

def get_multiline_input(prompt_text: str = "Enter text (type 'END' on a new line when done):") -> str:
    """Get multiline input from user."""
    console.print(f"[dim]{prompt_text}[/dim]")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def display_result(title: str, content: str, style: str = "green"):
    """Display formatted result in a panel."""
    console.print(Panel(Markdown(content), title=title, border_style=style))

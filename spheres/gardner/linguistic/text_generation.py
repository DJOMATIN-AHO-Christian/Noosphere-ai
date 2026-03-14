"""
🗣️ NooSphere — Intelligence Linguistique : Génération de Texte Créatif
=======================================================================

Cet experiment explore la capacité créative linguistique de l'IA en
générant du texte dans différents styles (poésie, narration, discours).

Théorie : L'intelligence linguistique implique non seulement la compréhension
mais aussi la PRODUCTION de langage élaboré. Un écrivain, un poète, un orateur
possèdent cette intelligence à un haut niveau.

Usage:
    python text_generation.py

Requirements:
    pip install transformers torch rich
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

console = Console()


def load_generator():
    """Load the text generation pipeline."""
    try:
        from transformers import pipeline
        console.print("[bold cyan]⏳ Loading text generation model...[/]")
        generator = pipeline(
            "text-generation",
            model="gpt2",
            max_new_tokens=150,
            do_sample=True,
            temperature=0.8,
            top_p=0.9,
        )
        console.print("[bold green]✅ Model loaded successfully![/]\n")
        return generator
    except ImportError:
        console.print("[bold red]❌ Error: transformers library not installed.[/]")
        console.print("Run: pip install transformers torch")
        sys.exit(1)


def generate_text(generator, prompts: list[dict]) -> list[dict]:
    """
    Generate text from different prompts representing various styles.

    Args:
        generator: Hugging Face text generation pipeline
        prompts: List of dicts with 'prompt', 'style', and 'description'

    Returns:
        List of generated texts with metadata
    """
    results = []
    for item in prompts:
        console.print(f"[cyan]📝 Generating {item['style']}...[/]")
        output = generator(item["prompt"], num_return_sequences=1)
        generated_text = output[0]["generated_text"]
        results.append({
            "style": item["style"],
            "description": item["description"],
            "prompt": item["prompt"],
            "generated": generated_text
        })
    return results


def display_results(results: list[dict]):
    """Display generated texts in styled panels."""
    for result in results:
        # Show only the generated continuation (not the prompt)
        full_text = result["generated"]

        console.print(Panel(
            f"[dim italic]Prompt: {result['prompt']}[/]\n\n"
            f"[white]{full_text}[/]",
            title=f"✍️ {result['style']}",
            subtitle=result["description"],
            border_style="magenta",
            width=80
        ))
        console.print()


def evaluate_creativity(results: list[dict]) -> dict:
    """
    Evaluate basic creativity metrics of generated texts.

    Metrics:
    - Vocabulary richness (unique words / total words)
    - Average sentence length
    - Lexical diversity
    """
    evaluations = {}
    for result in results:
        text = result["generated"]
        words = text.split()
        unique_words = set(w.lower().strip(".,!?;:\"'") for w in words)
        sentences = [s.strip() for s in text.split(".") if s.strip()]

        vocab_richness = len(unique_words) / len(words) if words else 0
        avg_sentence_len = len(words) / len(sentences) if sentences else 0

        evaluations[result["style"]] = {
            "total_words": len(words),
            "unique_words": len(unique_words),
            "vocab_richness": vocab_richness,
            "num_sentences": len(sentences),
            "avg_sentence_length": avg_sentence_len
        }

    return evaluations


def main():
    """Main experiment: Generate creative text in different styles."""
    console.print(Panel.fit(
        "[bold magenta]🗣️ NooSphere — Linguistic Intelligence[/]\n"
        "[white]Experiment: Creative Text Generation[/]\n\n"
        "[dim]Testing the AI's ability to produce language in different[/]\n"
        "[dim]creative styles: poetry, narrative, and persuasion.[/]",
        border_style="magenta"
    ))
    console.print()

    # Creative prompts across different linguistic styles
    prompts = [
        {
            "prompt": "In the quiet of the morning, the sun rises over",
            "style": "🌅 Poetic / Descriptive",
            "description": "Atmospheric, evocative prose"
        },
        {
            "prompt": "The detective entered the dark room and noticed",
            "style": "🔍 Narrative / Mystery",
            "description": "Storytelling with suspense"
        },
        {
            "prompt": "Ladies and gentlemen, today we stand at the crossroads of",
            "style": "🎤 Rhetorical / Persuasive",
            "description": "Public speaking and persuasion"
        },
        {
            "prompt": "The fundamental principles of quantum computing can be explained as",
            "style": "🔬 Scientific / Explanatory",
            "description": "Clear, structured exposition"
        },
        {
            "prompt": "Once upon a time, in a kingdom beyond the mountains,",
            "style": "🏰 Fairy Tale / Fantasy",
            "description": "Imaginative storytelling"
        },
    ]

    # Generate and display
    generator = load_generator()
    results = generate_text(generator, prompts)
    display_results(results)

    # Evaluate creativity metrics
    evaluations = evaluate_creativity(results)

    console.print(Panel.fit(
        "[bold]📊 Creativity Metrics[/]\n",
        border_style="cyan"
    ))

    from rich.table import Table
    table = Table(show_lines=True)
    table.add_column("Style", style="cyan")
    table.add_column("Words", justify="center")
    table.add_column("Unique", justify="center")
    table.add_column("Vocab Richness", justify="center", style="green")
    table.add_column("Sentences", justify="center")
    table.add_column("Avg Sent. Length", justify="center")

    for style, metrics in evaluations.items():
        table.add_row(
            style,
            str(metrics["total_words"]),
            str(metrics["unique_words"]),
            f"{metrics['vocab_richness']:.2%}",
            str(metrics["num_sentences"]),
            f"{metrics['avg_sentence_length']:.1f}"
        )

    console.print(table)


if __name__ == "__main__":
    main()

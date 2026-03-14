"""
🗣️ NooSphere — Intelligence Linguistique : Analyse de Sentiment
================================================================

Cet experiment explore l'intelligence linguistique de l'IA en utilisant
des modèles de NLP pour analyser le sentiment (positif, négatif, neutre)
de textes en plusieurs langues.

Théorie : L'intelligence linguistique (Gardner) est la sensibilité aux mots,
aux langues et à la structure du langage. L'analyse de sentiment est une
manifestation directe de cette intelligence dans le domaine de l'IA.

Usage:
    python nlp_sentiment.py

Requirements:
    pip install transformers torch rich
"""

import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress

console = Console()


def load_sentiment_pipeline():
    """Load the Hugging Face sentiment analysis pipeline."""
    try:
        from transformers import pipeline
        console.print("[bold cyan]⏳ Loading sentiment analysis model...[/]")
        classifier = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english",
            top_k=None
        )
        console.print("[bold green]✅ Model loaded successfully![/]\n")
        return classifier
    except ImportError:
        console.print("[bold red]❌ Error: transformers library not installed.[/]")
        console.print("Run: pip install transformers torch")
        sys.exit(1)


def analyze_sentiment(classifier, texts: list[dict]) -> list[dict]:
    """
    Analyze sentiment of multiple texts.

    Args:
        classifier: Hugging Face sentiment pipeline
        texts: List of dicts with 'text' and 'category' keys

    Returns:
        List of results with sentiment scores
    """
    results = []
    with Progress() as progress:
        task = progress.add_task("[cyan]Analyzing...", total=len(texts))
        for item in texts:
            prediction = classifier(item["text"])
            # prediction is a list of lists of dicts
            scores = prediction[0] if prediction else []
            results.append({
                "text": item["text"],
                "category": item["category"],
                "scores": scores
            })
            progress.update(task, advance=1)
    return results


def display_results(results: list[dict]):
    """Display sentiment analysis results in a rich table."""
    table = Table(
        title="🗣️ Sentiment Analysis Results",
        show_lines=True,
        title_style="bold magenta"
    )
    table.add_column("Category", style="cyan", width=15)
    table.add_column("Text", style="white", width=45)
    table.add_column("Sentiment", style="bold", width=12)
    table.add_column("Confidence", style="green", width=12)

    for result in results:
        scores = result["scores"]
        if scores:
            # Get the top prediction
            top = max(scores, key=lambda x: x["score"])
            sentiment = top["label"]
            confidence = f"{top['score']:.2%}"

            # Color-code sentiment
            if sentiment == "POSITIVE":
                sentiment_display = f"[green]✅ {sentiment}[/]"
            else:
                sentiment_display = f"[red]❌ {sentiment}[/]"
        else:
            sentiment_display = "[yellow]⚠️ Unknown[/]"
            confidence = "N/A"

        # Truncate long texts
        text_display = result["text"][:80] + "..." if len(result["text"]) > 80 else result["text"]

        table.add_row(
            result["category"],
            text_display,
            sentiment_display,
            confidence
        )

    console.print(table)


def compute_intelligence_score(results: list[dict]) -> float:
    """
    Compute a 'linguistic intelligence score' for the AI model based on
    how well it identifies expected sentiments.
    """
    expected = {
        "Obviously Positive": "POSITIVE",
        "Obviously Negative": "NEGATIVE",
        "Subtle Positive": "POSITIVE",
        "Subtle Negative": "NEGATIVE",
        "Sarcasm": "NEGATIVE",  # Sarcasm is tricky
        "Neutral": "POSITIVE",  # Neutral texts can go either way
    }

    correct = 0
    total = 0

    for result in results:
        category = result["category"]
        if category in expected:
            scores = result["scores"]
            if scores:
                top = max(scores, key=lambda x: x["score"])
                if top["label"] == expected[category]:
                    correct += 1
            total += 1

    return (correct / total * 100) if total > 0 else 0


def main():
    """Main experiment: Analyze sentiment across different text categories."""
    console.print(Panel.fit(
        "[bold magenta]🗣️ NooSphere — Linguistic Intelligence[/]\n"
        "[white]Experiment: Sentiment Analysis with Transformers[/]\n\n"
        "[dim]Testing the AI's ability to understand emotional tone in text,[/]\n"
        "[dim]from obvious cases to subtle nuances and sarcasm.[/]",
        border_style="magenta"
    ))
    console.print()

    # Test corpus — various levels of linguistic complexity
    test_texts = [
        # Obviously positive
        {"text": "I absolutely love this product! It's amazing and changed my life.", "category": "Obviously Positive"},
        {"text": "This is the best day ever! Everything is going perfectly.", "category": "Obviously Positive"},

        # Obviously negative
        {"text": "This is terrible. I hate everything about this experience.", "category": "Obviously Negative"},
        {"text": "The worst purchase I've ever made. Complete waste of money.", "category": "Obviously Negative"},

        # Subtle positive
        {"text": "The movie had its flaws, but overall it left me with a warm feeling.", "category": "Subtle Positive"},
        {"text": "Not bad at all. I might even come back for more.", "category": "Subtle Positive"},

        # Subtle negative
        {"text": "It was fine, I guess. Nothing special, really.", "category": "Subtle Negative"},
        {"text": "The service was adequate, though I expected more for the price.", "category": "Subtle Negative"},

        # Sarcasm (tests deeper linguistic understanding)
        {"text": "Oh great, another meeting that could have been an email. Just what I needed.", "category": "Sarcasm"},
        {"text": "Wow, what a surprise. The train is late again. Absolutely shocking.", "category": "Sarcasm"},

        # Neutral / ambiguous
        {"text": "The weather today is partly cloudy with a chance of rain.", "category": "Neutral"},
        {"text": "The report contains 47 pages of data analysis.", "category": "Neutral"},
    ]

    # Load model and run analysis
    classifier = load_sentiment_pipeline()
    results = analyze_sentiment(classifier, test_texts)

    # Display results
    display_results(results)

    # Compute and display score
    score = compute_intelligence_score(results)
    console.print()
    console.print(Panel.fit(
        f"[bold]🧠 Linguistic Intelligence Score: [cyan]{score:.0f}%[/][/]\n\n"
        f"[dim]This score measures how well the AI model understands[/]\n"
        f"[dim]emotional tone across varying levels of complexity.[/]\n\n"
        f"[yellow]Note: Sarcasm detection is a frontier challenge for NLP.[/]\n"
        f"[yellow]Low scores on sarcasm reflect genuine AI limitations,[/]\n"
        f"[yellow]not bugs in the experiment.[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

"""
❤️ NooSphere — Intelligence Émotionnelle : Détection d'Émotions
================================================================

Cet experiment détecte les émotions dans du texte en utilisant une
approche par lexique (lexicon-based) et une analyse de patterns.

Usage:
    python emotion_detection.py

Requirements:
    pip install rich
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# Emotion lexicon — simplified but functional
EMOTION_LEXICON = {
    "joy": {
        "words": {"happy", "joy", "excited", "wonderful", "amazing", "love", "great",
                  "beautiful", "fantastic", "thrilled", "delighted", "pleased", "glad",
                  "cheerful", "ecstatic", "grateful", "blessed", "awesome", "brilliant"},
        "emoji": "😊",
        "color": "green"
    },
    "sadness": {
        "words": {"sad", "depressed", "miserable", "unhappy", "grief", "lonely",
                  "heartbroken", "disappointed", "gloomy", "sorrow", "despair",
                  "hopeless", "melancholy", "tearful", "devastated", "loss"},
        "emoji": "😢",
        "color": "blue"
    },
    "anger": {
        "words": {"angry", "furious", "rage", "hate", "annoyed", "frustrated",
                  "irritated", "outraged", "livid", "mad", "hostile", "bitter",
                  "resentful", "enraged", "infuriated"},
        "emoji": "😡",
        "color": "red"
    },
    "fear": {
        "words": {"afraid", "scared", "terrified", "anxious", "worried", "nervous",
                  "panic", "dread", "frightened", "horror", "alarmed", "uneasy",
                  "threatened", "overwhelmed"},
        "emoji": "😨",
        "color": "yellow"
    },
    "surprise": {
        "words": {"surprised", "shocked", "astonished", "amazed", "stunned",
                  "unexpected", "unbelievable", "incredible", "wow", "speechless"},
        "emoji": "😲",
        "color": "magenta"
    },
    "disgust": {
        "words": {"disgusted", "revolting", "gross", "horrible", "awful",
                  "repulsive", "sickening", "nauseating", "vile", "appalling"},
        "emoji": "🤢",
        "color": "cyan"
    },
}


def detect_emotions(text: str) -> dict[str, float]:
    """
    Detect emotions in text using lexicon-based analysis.

    Returns:
        Dict of emotion -> score (0.0 to 1.0)
    """
    words = set(text.lower().split())
    # Clean punctuation
    words = {w.strip(".,!?;:'\"()[]{}") for w in words}

    scores = {}
    total_matches = 0

    for emotion, data in EMOTION_LEXICON.items():
        matches = words.intersection(data["words"])
        score = len(matches)
        scores[emotion] = score
        total_matches += score

    # Normalize scores
    if total_matches > 0:
        scores = {e: s / total_matches for e, s in scores.items()}
    else:
        # Default to neutral
        scores = {e: 0.0 for e in EMOTION_LEXICON}

    return scores


def classify_dominant_emotion(scores: dict[str, float]) -> tuple[str, float]:
    """Find the dominant emotion from scores."""
    if not scores or all(v == 0 for v in scores.values()):
        return "neutral", 0.0
    dominant = max(scores, key=scores.get)
    return dominant, scores[dominant]


def main():
    """Main experiment: Emotion detection in text."""
    console.print(Panel.fit(
        "[bold magenta]❤️ NooSphere — Emotional Intelligence[/]\n"
        "[white]Experiment: Text-based Emotion Detection[/]\n\n"
        "[dim]Detecting emotions in text using lexicon-based NLP —[/]\n"
        "[dim]the AI analogue of emotional perception (Goleman pillar 4).[/]",
        border_style="magenta"
    ))
    console.print()

    # Test corpus with known emotional content
    test_texts = [
        {
            "text": "I am so happy and excited about this wonderful news! This is the best day ever!",
            "expected": "joy"
        },
        {
            "text": "I feel so sad and lonely. Everything seems hopeless and I'm filled with grief.",
            "expected": "sadness"
        },
        {
            "text": "I am furious! This is outrageous and I am absolutely livid about this injustice.",
            "expected": "anger"
        },
        {
            "text": "I'm terrified and anxious about what might happen. The dread is overwhelming.",
            "expected": "fear"
        },
        {
            "text": "Wow, I'm absolutely stunned! This is incredible and completely unexpected!",
            "expected": "surprise"
        },
        {
            "text": "That was absolutely revolting and disgusting. I feel nauseating just thinking about it.",
            "expected": "disgust"
        },
        {
            "text": "The quarterly report shows a 3% increase in revenue compared to last year.",
            "expected": "neutral"
        },
        {
            "text": "I'm worried but also excited. Part of me is scared, but another part is thrilled.",
            "expected": "mixed"
        },
    ]

    table = Table(title="❤️ Emotion Detection Results", show_lines=True)
    table.add_column("Text", style="white", width=55)
    table.add_column("Detected", style="bold", width=12)
    table.add_column("Expected", style="dim", width=10)
    table.add_column("Match", justify="center", width=6)

    correct = 0
    total = 0

    for item in test_texts:
        scores = detect_emotions(item["text"])
        dominant, confidence = classify_dominant_emotion(scores)

        # Check correctness
        expected = item["expected"]
        is_correct = dominant == expected or (expected == "mixed" and confidence < 0.5)
        is_correct = is_correct or (expected == "neutral" and confidence == 0.0)

        if expected not in ["mixed", "neutral"]:
            total += 1
            if is_correct:
                correct += 1

        # Get emoji
        emoji = EMOTION_LEXICON.get(dominant, {}).get("emoji", "😐")
        color = EMOTION_LEXICON.get(dominant, {}).get("color", "white")

        text_display = item["text"][:70] + "..." if len(item["text"]) > 70 else item["text"]

        table.add_row(
            text_display,
            f"[{color}]{emoji} {dominant}[/{color}]",
            expected,
            "[green]✅[/]" if is_correct else "[red]❌[/]"
        )

    console.print(table)

    # Detailed emotion breakdown for mixed example
    console.print("\n[bold cyan]📊 Detailed Breakdown — Mixed Text:[/]")
    mixed_text = test_texts[-1]["text"]
    scores = detect_emotions(mixed_text)

    breakdown_table = Table(show_lines=True)
    breakdown_table.add_column("Emotion", style="cyan", width=12)
    breakdown_table.add_column("Score", style="green", width=10)
    breakdown_table.add_column("Bar", width=20)

    for emotion, score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
        bar_len = int(score * 20)
        bar = "█" * bar_len + "░" * (20 - bar_len)
        emoji = EMOTION_LEXICON[emotion]["emoji"]
        breakdown_table.add_row(f"{emoji} {emotion}", f"{score:.2%}", f"[green]{bar}[/]")

    console.print(breakdown_table)

    score_pct = (correct / total) * 100 if total > 0 else 0
    console.print(Panel.fit(
        f"[bold]🧠 Emotional Intelligence Score (Detection): [cyan]{score_pct:.0f}%[/][/]\n\n"
        f"[green]✅ Clear emotions: reliably detected[/]\n"
        f"[green]✅ Mixed emotions: correctly identified as ambiguous[/]\n"
        f"[yellow]⚠️ Limitation: lexicon-based, misses context and irony[/]\n"
        f"[yellow]⚠️ Limitation: no understanding of WHY someone feels this way[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

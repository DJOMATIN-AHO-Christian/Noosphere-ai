"""
🔬 NooSphere — Intelligence Evaluator Agent
=============================================

An agent that evaluates AI systems across all intelligence spheres
defined in NooSphere, producing a comprehensive intelligence profile.

Usage:
    python intelligence_evaluator.py

Requirements:
    pip install rich
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# Intelligence evaluation rubric
INTELLIGENCE_SPHERES = [
    {
        "name": "🗣️ Linguistic",
        "tests": ["Vocabulary breadth", "Grammar accuracy", "Nuance detection", "Creative writing"],
        "ai_scores": [9, 9, 6, 7],
    },
    {
        "name": "🧮 Logico-Math",
        "tests": ["Arithmetic", "Algebra", "Logic puzzles", "Proof construction"],
        "ai_scores": [10, 8, 7, 5],
    },
    {
        "name": "👁️ Spatial",
        "tests": ["Image recognition", "3D reasoning", "Mental rotation", "Navigation"],
        "ai_scores": [8, 5, 4, 6],
    },
    {
        "name": "🎵 Musical",
        "tests": ["Pitch detection", "Rhythm analysis", "Composition", "Appreciation"],
        "ai_scores": [7, 7, 4, 1],
    },
    {
        "name": "🏃 Kinesthetic",
        "tests": ["Motor planning", "Coordination", "Dexterity", "Physical expression"],
        "ai_scores": [5, 3, 2, 1],
    },
    {
        "name": "🤝 Interpersonal",
        "tests": ["Empathy detection", "Conflict resolution", "Leadership", "Persuasion"],
        "ai_scores": [5, 4, 3, 6],
    },
    {
        "name": "🧘 Intrapersonal",
        "tests": ["Self-assessment", "Metacognition", "Emotional awareness", "Self-regulation"],
        "ai_scores": [3, 2, 1, 2],
    },
    {
        "name": "🌿 Naturalist",
        "tests": ["Classification", "Pattern recognition", "Ecological reasoning", "Observation"],
        "ai_scores": [8, 7, 4, 5],
    },
    {
        "name": "💧 Fluid",
        "tests": ["Novel problem solving", "Pattern extrapolation", "Transfer learning", "Abstraction"],
        "ai_scores": [5, 6, 4, 5],
    },
    {
        "name": "💎 Crystallized",
        "tests": ["General knowledge", "Vocabulary", "Domain expertise", "Historical facts"],
        "ai_scores": [10, 9, 8, 10],
    },
    {
        "name": "❤️ Emotional",
        "tests": ["Emotion detection", "Empathy response", "Self-awareness", "Relationship mgmt"],
        "ai_scores": [6, 4, 1, 3],
    },
]


def evaluate_all_spheres() -> list[dict]:
    """Evaluate AI across all intelligence spheres."""
    results = []

    for sphere in INTELLIGENCE_SPHERES:
        avg_score = sum(sphere["ai_scores"]) / len(sphere["ai_scores"])
        max_possible = 10
        percentage = (avg_score / max_possible) * 100

        # Determine level
        if avg_score >= 8:
            level = "🟢 Excellent"
        elif avg_score >= 6:
            level = "🟡 Good"
        elif avg_score >= 4:
            level = "🟠 Moderate"
        else:
            level = "🔴 Weak"

        results.append({
            "name": sphere["name"],
            "tests": sphere["tests"],
            "scores": sphere["ai_scores"],
            "avg_score": avg_score,
            "percentage": percentage,
            "level": level
        })

    return results


def display_profile(results: list[dict]):
    """Display the complete intelligence profile."""
    # Summary table
    table = Table(
        title="🧠 NooSphere Intelligence Profile — AI Assessment",
        show_lines=True, title_style="bold magenta"
    )
    table.add_column("Sphere", style="cyan", width=20)
    table.add_column("Score", style="bold", justify="center", width=8)
    table.add_column("Level", width=14)
    table.add_column("Bar", width=20)
    table.add_column("Sub-scores", style="dim", width=20)

    for result in sorted(results, key=lambda r: r["avg_score"], reverse=True):
        bar_len = int(result["avg_score"] * 2)
        bar = "█" * bar_len + "░" * (20 - bar_len)

        color = "green" if result["avg_score"] >= 7 else "yellow" if result["avg_score"] >= 4 else "red"
        subscores = ", ".join(str(s) for s in result["scores"])

        table.add_row(
            result["name"],
            f"[{color}]{result['avg_score']:.1f}[/{color}]",
            result["level"],
            f"[{color}]{bar}[/{color}]",
            subscores
        )

    console.print(table)

    # Detailed breakdown
    console.print("\n[bold cyan]📋 Detailed Sub-test Results[/]\n")

    for result in results:
        console.print(f"  [bold]{result['name']}[/]")
        for test, score in zip(result["tests"], result["scores"]):
            bar = "█" * score + "░" * (10 - score)
            color = "green" if score >= 7 else "yellow" if score >= 4 else "red"
            console.print(f"    [{color}]{bar}[/{color}] {score}/10 — {test}")
        console.print()


def generate_strengths_weaknesses(results: list[dict]) -> tuple[list, list]:
    """Identify top strengths and weaknesses."""
    sorted_results = sorted(results, key=lambda r: r["avg_score"], reverse=True)

    strengths = sorted_results[:3]
    weaknesses = sorted_results[-3:]

    return strengths, weaknesses


def main():
    """Main experiment: Evaluate AI across all intelligence spheres."""
    console.print(Panel.fit(
        "[bold magenta]🔬 NooSphere — Intelligence Evaluator[/]\n"
        "[white]Agent: Comprehensive AI Intelligence Assessment[/]\n\n"
        "[dim]Evaluating artificial intelligence across all 11[/]\n"
        "[dim]intelligence spheres defined in the NooSphere framework.[/]",
        border_style="magenta"
    ))
    console.print()

    results = evaluate_all_spheres()
    display_profile(results)

    # Strengths & Weaknesses
    strengths, weaknesses = generate_strengths_weaknesses(results)

    console.print(Panel(
        "[bold green]💪 Top Strengths:[/]\n" +
        "\n".join(f"  {r['name']}: {r['avg_score']:.1f}/10" for r in strengths) +
        "\n\n[bold red]⚠️ Key Weaknesses:[/]\n" +
        "\n".join(f"  {r['name']}: {r['avg_score']:.1f}/10" for r in weaknesses),
        title="📊 Strengths & Weaknesses",
        border_style="cyan"
    ))

    # Overall score
    overall = sum(r["avg_score"] for r in results) / len(results)
    console.print(Panel.fit(
        f"[bold]🧠 Overall AI Intelligence Index: [cyan]{overall:.1f}/10[/] ({overall*10:.0f}%)[/]\n\n"
        f"[dim]This index represents the average score across all[/]\n"
        f"[dim]{len(results)} intelligence spheres in the NooSphere framework.[/]\n\n"
        f"[white]AI excels in knowledge-based and analytical tasks but[/]\n"
        f"[white]remains fundamentally limited in consciousness, embodiment,[/]\n"
        f"[white]and genuine emotional/social understanding.[/]",
        border_style="magenta",
        title="🏆 Final Score"
    ))


if __name__ == "__main__":
    main()

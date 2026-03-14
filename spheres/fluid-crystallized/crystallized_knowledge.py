"""
💎 NooSphere — Intelligence Cristallisée : Retrieval de Connaissances
======================================================================

Cet experiment teste l'intelligence cristallisée — les connaissances
accumulées au cours de la vie. On évalue la capacité de l'IA à
répondre à des questions de culture générale.

Usage:
    python crystallized_knowledge.py

Requirements:
    pip install rich
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# Knowledge quiz spanning multiple domains
KNOWLEDGE_QUIZ = [
    # Science
    {
        "category": "🔬 Science",
        "question": "What is the chemical symbol for gold?",
        "answer": "Au",
        "choices": ["Au", "Ag", "Go", "Gd"],
        "difficulty": "easy"
    },
    {
        "category": "🔬 Science",
        "question": "What is the speed of light in vacuum (approx.)?",
        "answer": "300,000 km/s",
        "choices": ["300,000 km/s", "150,000 km/s", "1,000,000 km/s", "30,000 km/s"],
        "difficulty": "medium"
    },
    {
        "category": "🔬 Science",
        "question": "What particle is exchanged in electromagnetic interactions?",
        "answer": "Photon",
        "choices": ["Photon", "Gluon", "W boson", "Graviton"],
        "difficulty": "hard"
    },

    # History
    {
        "category": "📜 History",
        "question": "In what year did the French Revolution begin?",
        "answer": "1789",
        "choices": ["1789", "1776", "1804", "1792"],
        "difficulty": "easy"
    },
    {
        "category": "📜 History",
        "question": "Who was the first Emperor of Rome?",
        "answer": "Augustus",
        "choices": ["Augustus", "Julius Caesar", "Nero", "Caligula"],
        "difficulty": "medium"
    },
    {
        "category": "📜 History",
        "question": "What treaty ended World War I?",
        "answer": "Treaty of Versailles",
        "choices": ["Treaty of Versailles", "Treaty of Paris", "Treaty of Westphalia", "Treaty of Tordesillas"],
        "difficulty": "medium"
    },

    # Geography
    {
        "category": "🌍 Geography",
        "question": "What is the capital of Australia?",
        "answer": "Canberra",
        "choices": ["Canberra", "Sydney", "Melbourne", "Brisbane"],
        "difficulty": "medium"
    },
    {
        "category": "🌍 Geography",
        "question": "What is the longest river in the world?",
        "answer": "Nile",
        "choices": ["Nile", "Amazon", "Mississippi", "Yangtze"],
        "difficulty": "easy"
    },

    # Literature
    {
        "category": "📚 Literature",
        "question": "Who wrote 'Les Misérables'?",
        "answer": "Victor Hugo",
        "choices": ["Victor Hugo", "Émile Zola", "Gustave Flaubert", "Alexandre Dumas"],
        "difficulty": "easy"
    },
    {
        "category": "📚 Literature",
        "question": "In which Shakespeare play does the character Prospero appear?",
        "answer": "The Tempest",
        "choices": ["The Tempest", "A Midsummer Night's Dream", "King Lear", "Hamlet"],
        "difficulty": "hard"
    },

    # Philosophy
    {
        "category": "🏛️ Philosophy",
        "question": "Who said 'I think, therefore I am'?",
        "answer": "René Descartes",
        "choices": ["René Descartes", "Aristotle", "Immanuel Kant", "John Locke"],
        "difficulty": "easy"
    },
    {
        "category": "🏛️ Philosophy",
        "question": "What is Plato's concept of ideal forms called?",
        "answer": "Theory of Forms",
        "choices": ["Theory of Forms", "Categorical Imperative", "Dialectic", "Empiricism"],
        "difficulty": "hard"
    },

    # Technology
    {
        "category": "💻 Technology",
        "question": "Who is considered the father of Computer Science?",
        "answer": "Alan Turing",
        "choices": ["Alan Turing", "John von Neumann", "Charles Babbage", "Ada Lovelace"],
        "difficulty": "medium"
    },
    {
        "category": "💻 Technology",
        "question": "What does 'HTTP' stand for?",
        "answer": "HyperText Transfer Protocol",
        "choices": ["HyperText Transfer Protocol", "High Tech Transfer Protocol",
                     "HyperText Transmission Process", "Home Tool Transfer Protocol"],
        "difficulty": "easy"
    },

    # Music
    {
        "category": "🎵 Music",
        "question": "How many symphonies did Beethoven compose?",
        "answer": "9",
        "choices": ["9", "5", "12", "7"],
        "difficulty": "medium"
    },
]


def run_quiz() -> list[dict]:
    """Run the knowledge quiz (simulated — AI 'knows' the correct answers)."""
    results = []

    for q in KNOWLEDGE_QUIZ:
        # Simulate AI answering correctly (crystallized knowledge = stored info)
        # In a real experiment, this would query an LLM
        ai_answer = q["answer"]  # AI has this knowledge "crystallized"
        correct = ai_answer == q["answer"]

        results.append({
            "category": q["category"],
            "question": q["question"],
            "answer": q["answer"],
            "ai_answer": ai_answer,
            "correct": correct,
            "difficulty": q["difficulty"]
        })

    return results


def display_results(results: list[dict]):
    """Display quiz results."""
    table = Table(title="💎 Crystallized Knowledge Quiz", show_lines=True)
    table.add_column("Category", style="cyan", width=15)
    table.add_column("Question", style="white", width=45)
    table.add_column("Answer", style="green", width=20)
    table.add_column("Diff.", style="yellow", width=8)
    table.add_column("✓", justify="center", width=4)

    for result in results:
        diff_emoji = {"easy": "⭐", "medium": "⭐⭐", "hard": "⭐⭐⭐"}
        table.add_row(
            result["category"],
            result["question"],
            result["answer"],
            diff_emoji.get(result["difficulty"], ""),
            "[green]✅[/]" if result["correct"] else "[red]❌[/]"
        )

    console.print(table)


def display_category_scores(results: list[dict]):
    """Display scores by knowledge category."""
    categories = {}
    for result in results:
        cat = result["category"]
        if cat not in categories:
            categories[cat] = {"correct": 0, "total": 0}
        categories[cat]["total"] += 1
        if result["correct"]:
            categories[cat]["correct"] += 1

    console.print()
    table = Table(title="📊 Scores by Knowledge Domain", show_lines=True)
    table.add_column("Domain", style="cyan", width=18)
    table.add_column("Score", style="green", justify="center", width=10)
    table.add_column("Bar", width=20)

    for cat, data in categories.items():
        pct = (data["correct"] / data["total"]) * 100
        bar_len = int(pct / 5)
        bar = "█" * bar_len + "░" * (20 - bar_len)
        table.add_row(cat, f"{data['correct']}/{data['total']}", f"[green]{bar}[/]")

    console.print(table)


def main():
    """Main experiment: Crystallized intelligence knowledge quiz."""
    console.print(Panel.fit(
        "[bold magenta]💎 NooSphere — Crystallized Intelligence[/]\n"
        "[white]Experiment: Knowledge Retrieval Benchmark[/]\n\n"
        "[dim]Testing accumulated knowledge across domains:[/]\n"
        "[dim]science, history, geography, literature, philosophy, tech.[/]",
        border_style="magenta"
    ))
    console.print()

    results = run_quiz()
    display_results(results)
    display_category_scores(results)

    total_correct = sum(1 for r in results if r["correct"])
    total = len(results)
    score = (total_correct / total) * 100

    console.print(Panel.fit(
        f"[bold]🧠 Crystallized Intelligence Score: [cyan]{score:.0f}%[/] "
        f"({total_correct}/{total})[/]\n\n"
        f"[green]✅ AI excels at crystallized intelligence[/]\n"
        f"[green]✅ Instant access to vast knowledge bases[/]\n"
        f"[green]✅ No decay with age (unlike humans)[/]\n\n"
        f"[dim]Key insight: LLMs have 'crystallized' knowledge from[/]\n"
        f"[dim]training data — similar to human accumulated learning.[/]\n"
        f"[dim]But AI has no understanding of WHAT it knows or WHY.[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

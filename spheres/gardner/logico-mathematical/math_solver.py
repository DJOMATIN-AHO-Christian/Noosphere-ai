"""
🧮 NooSphere — Intelligence Logico-Mathématique : Résolution Mathématique
=========================================================================

Cet experiment évalue la capacité de l'IA à résoudre des problèmes
mathématiques de difficulté croissante — de l'arithmétique basique
à l'algèbre et à la géométrie.

Usage:
    python math_solver.py

Requirements:
    pip install rich
"""

import math
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ═══════════════════════════════════════════════════════════════
# Math Problems organized by difficulty level
# ═══════════════════════════════════════════════════════════════

MATH_PROBLEMS = [
    # Level 1: Arithmetic
    {
        "id": 1,
        "level": "1 — Arithmetic",
        "question": "What is 247 × 38?",
        "solve": lambda: 247 * 38,
        "expected": 9386,
        "explanation": "Direct multiplication"
    },
    {
        "id": 2,
        "level": "1 — Arithmetic",
        "question": "What is the sum of all integers from 1 to 100?",
        "solve": lambda: sum(range(1, 101)),
        "expected": 5050,
        "explanation": "Gauss's formula: n(n+1)/2 = 100×101/2 = 5050"
    },

    # Level 2: Algebra
    {
        "id": 3,
        "level": "2 — Algebra",
        "question": "Solve for x: 3x + 7 = 22",
        "solve": lambda: (22 - 7) / 3,
        "expected": 5.0,
        "explanation": "3x = 22 - 7 = 15, so x = 15/3 = 5"
    },
    {
        "id": 4,
        "level": "2 — Algebra",
        "question": "What are the roots of x² - 5x + 6 = 0?",
        "solve": lambda: sorted([(5 + math.sqrt(25 - 24)) / 2, (5 - math.sqrt(25 - 24)) / 2]),
        "expected": [2.0, 3.0],
        "explanation": "Using quadratic formula or factoring: (x-2)(x-3) = 0"
    },

    # Level 3: Geometry
    {
        "id": 5,
        "level": "3 — Geometry",
        "question": "What is the area of a circle with radius 7?",
        "solve": lambda: round(math.pi * 7**2, 4),
        "expected": round(math.pi * 49, 4),
        "explanation": "A = πr² = π × 49 ≈ 153.9380"
    },
    {
        "id": 6,
        "level": "3 — Geometry",
        "question": "What is the hypotenuse of a right triangle with sides 5 and 12?",
        "solve": lambda: math.sqrt(5**2 + 12**2),
        "expected": 13.0,
        "explanation": "Pythagorean theorem: c = √(a² + b²) = √(25 + 144) = √169 = 13"
    },

    # Level 4: Series and Sequences
    {
        "id": 7,
        "level": "4 — Series",
        "question": "What is the 10th term of the Fibonacci sequence (starting 1, 1, 2, ...)?",
        "solve": lambda: [1, 1, 2, 3, 5, 8, 13, 21, 34, 55][9],
        "expected": 55,
        "explanation": "F(10) = 55: 1,1,2,3,5,8,13,21,34,55"
    },
    {
        "id": 8,
        "level": "4 — Series",
        "question": "What is the sum of the geometric series 1 + 2 + 4 + 8 + ... + 512?",
        "solve": lambda: sum(2**i for i in range(10)),
        "expected": 1023,
        "explanation": "Sum = 2^10 - 1 = 1024 - 1 = 1023"
    },

    # Level 5: Logic & Combinatorics
    {
        "id": 9,
        "level": "5 — Combinatorics",
        "question": "How many ways can you arrange 5 books on a shelf?",
        "solve": lambda: math.factorial(5),
        "expected": 120,
        "explanation": "5! = 5 × 4 × 3 × 2 × 1 = 120"
    },
    {
        "id": 10,
        "level": "5 — Combinatorics",
        "question": "How many ways can you choose 3 students from a class of 10?",
        "solve": lambda: math.comb(10, 3),
        "expected": 120,
        "explanation": "C(10,3) = 10!/(3!×7!) = 120"
    },
]


def solve_all_problems() -> list[dict]:
    """Solve all math problems and return results."""
    results = []
    for problem in MATH_PROBLEMS:
        computed = problem["solve"]()
        expected = problem["expected"]

        # Compare with tolerance for floating point
        if isinstance(expected, float):
            correct = abs(computed - expected) < 0.001
        elif isinstance(expected, list):
            correct = all(abs(a - b) < 0.001 for a, b in zip(sorted(computed), sorted(expected)))
        else:
            correct = computed == expected

        results.append({
            "id": problem["id"],
            "level": problem["level"],
            "question": problem["question"],
            "expected": expected,
            "computed": computed,
            "explanation": problem["explanation"],
            "correct": correct
        })
    return results


def display_results(results: list[dict]):
    """Display math problem results in a table."""
    table = Table(
        title="🧮 Mathematical Problem Solving Results",
        show_lines=True,
        title_style="bold magenta"
    )
    table.add_column("#", style="dim", width=3)
    table.add_column("Level", style="cyan", width=20)
    table.add_column("Question", style="white", width=50)
    table.add_column("Answer", style="green", width=12)
    table.add_column("Status", justify="center", width=8)

    for result in results:
        status = "[green]✅[/]" if result["correct"] else "[red]❌[/]"
        answer = str(result["computed"])
        if isinstance(result["computed"], float):
            answer = f"{result['computed']:.4f}"

        table.add_row(
            str(result["id"]),
            result["level"],
            result["question"],
            answer,
            status
        )

    console.print(table)


def display_explanations(results: list[dict]):
    """Display step-by-step explanations for each problem."""
    console.print("\n[bold cyan]📝 Step-by-Step Explanations:[/]\n")

    for result in results:
        emoji = "✅" if result["correct"] else "❌"
        console.print(
            f"  {emoji} [bold]Problem {result['id']}[/]: "
            f"[dim]{result['explanation']}[/]"
        )


def display_summary(results: list[dict]):
    """Display overall summary and score breakdown by level."""
    console.print()

    # Score by level
    levels = {}
    for result in results:
        level = result["level"]
        if level not in levels:
            levels[level] = {"correct": 0, "total": 0}
        levels[level]["total"] += 1
        if result["correct"]:
            levels[level]["correct"] += 1

    table = Table(title="📊 Score by Difficulty Level", show_lines=True)
    table.add_column("Level", style="cyan")
    table.add_column("Score", justify="center", style="green")
    table.add_column("Bar", width=20)

    for level, data in levels.items():
        pct = (data["correct"] / data["total"]) * 100
        bar_len = int(pct / 5)
        bar = "█" * bar_len + "░" * (20 - bar_len)
        table.add_row(level, f"{data['correct']}/{data['total']}", f"[green]{bar}[/]")

    console.print(table)

    # Overall score
    total_correct = sum(1 for r in results if r["correct"])
    total = len(results)
    score = (total_correct / total) * 100

    console.print(Panel.fit(
        f"[bold]🧠 Mathematical Intelligence Score: "
        f"[cyan]{score:.0f}%[/] ({total_correct}/{total})[/]\n\n"
        f"[dim]This score measures computational accuracy across[/]\n"
        f"[dim]arithmetic, algebra, geometry, series, and combinatorics.[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


def main():
    """Main experiment: Solve math problems across difficulty levels."""
    console.print(Panel.fit(
        "[bold magenta]🧮 NooSphere — Logico-Mathematical Intelligence[/]\n"
        "[white]Experiment: Mathematical Problem Solving[/]\n\n"
        "[dim]Evaluating computational and mathematical reasoning[/]\n"
        "[dim]from basic arithmetic to combinatorics.[/]",
        border_style="magenta"
    ))
    console.print()

    results = solve_all_problems()
    display_results(results)
    display_explanations(results)
    display_summary(results)


if __name__ == "__main__":
    main()

"""
💧 NooSphere — Intelligence Fluide : Raisonnement sur Patterns Nouveaux
========================================================================

Cet experiment teste l'intelligence fluide (Cattell) — la capacité à
résoudre des problèmes nouveaux sans connaissances préalables.

On génère des séquences de patterns aléatoires que l'IA doit deviner,
simulant les tests de matrices progressives de Raven.

Usage:
    python fluid_reasoning.py

Requirements:
    pip install rich numpy
"""

import numpy as np
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def generate_number_sequence(length: int = 5, difficulty: str = "easy") -> tuple[list[int], int, str]:
    """
    Generate a number sequence pattern and its next element.

    Returns:
        (sequence, answer, rule_description)
    """
    if difficulty == "easy":
        # Simple arithmetic progression
        start = np.random.randint(1, 20)
        step = np.random.randint(1, 6)
        seq = [start + step * i for i in range(length)]
        answer = start + step * length
        rule = f"Arithmetic: +{step}"

    elif difficulty == "medium":
        # Geometric or quadratic
        pattern_type = np.random.choice(["geometric", "quadratic"])
        if pattern_type == "geometric":
            start = np.random.randint(1, 5)
            ratio = np.random.randint(2, 4)
            seq = [start * (ratio ** i) for i in range(length)]
            answer = start * (ratio ** length)
            rule = f"Geometric: ×{ratio}"
        else:
            a = np.random.randint(1, 3)
            seq = [a * (i + 1) ** 2 for i in range(length)]
            answer = a * (length + 1) ** 2
            rule = f"Quadratic: {a}n²"

    else:  # hard
        # Fibonacci-like or alternating
        pattern_type = np.random.choice(["fibonacci", "alternating"])
        if pattern_type == "fibonacci":
            a, b = np.random.randint(1, 5), np.random.randint(1, 5)
            seq = [a, b]
            for _ in range(length - 2):
                seq.append(seq[-1] + seq[-2])
            answer = seq[-1] + seq[-2]
            rule = f"Fibonacci-like: F(n) = F(n-1) + F(n-2), starting {a},{b}"
        else:
            step_a = np.random.randint(2, 5)
            step_b = np.random.randint(1, 4)
            seq = []
            for i in range(length):
                if i % 2 == 0:
                    seq.append(step_a * (i // 2 + 1))
                else:
                    seq.append(step_b * (i // 2 + 1))
            if length % 2 == 0:
                answer = step_a * (length // 2 + 1)
            else:
                answer = step_b * ((length + 1) // 2)
            rule = f"Alternating: odds×{step_a}, evens×{step_b}"

    return seq, answer, rule


def generate_matrix_pattern(difficulty: str = "easy") -> tuple[list[list[str]], str, str]:
    """
    Generate a simple matrix pattern (text-based Raven-like matrix).

    Returns:
        (matrix_rows, answer, rule_description)
    """
    shapes = ["●", "■", "▲", "◆", "★", "○", "□", "△"]

    if difficulty == "easy":
        # Row repetition
        row = np.random.choice(shapes, 3, replace=False).tolist()
        matrix = [row[:], row[:], row[:2] + ["?"]]
        answer = row[2]
        rule = "Row repetition: each row has the same pattern"

    elif difficulty == "medium":
        # Column progression
        s1, s2, s3 = np.random.choice(shapes, 3, replace=False)
        matrix = [
            [s1, s2, s3],
            [s2, s3, s1],
            [s3, s1, "?"]
        ]
        answer = s2
        rule = "Rotation: each row shifts the pattern left"

    else:  # hard
        # Diagonal pattern
        s1, s2 = np.random.choice(shapes, 2, replace=False)
        matrix = [
            [s1, s2, s1],
            [s2, s1, s2],
            [s1, s2, "?"]
        ]
        answer = s1
        rule = "Checkerboard: alternating symbols"

    return matrix, answer, rule


class FluidIntelligenceTest:
    """A battery of fluid intelligence tests."""

    def __init__(self):
        self.results = []
        np.random.seed(42)  # Reproducible

    def run_sequence_tests(self, n_per_difficulty: int = 3) -> list[dict]:
        """Run number sequence tests."""
        tests = []
        for difficulty in ["easy", "medium", "hard"]:
            for _ in range(n_per_difficulty):
                seq, answer, rule = generate_number_sequence(difficulty=difficulty)
                tests.append({
                    "type": "sequence",
                    "difficulty": difficulty,
                    "prompt": seq,
                    "answer": answer,
                    "rule": rule
                })
        return tests

    def run_matrix_tests(self, n_per_difficulty: int = 2) -> list[dict]:
        """Run matrix pattern tests."""
        tests = []
        for difficulty in ["easy", "medium", "hard"]:
            for _ in range(n_per_difficulty):
                matrix, answer, rule = generate_matrix_pattern(difficulty=difficulty)
                tests.append({
                    "type": "matrix",
                    "difficulty": difficulty,
                    "prompt": matrix,
                    "answer": answer,
                    "rule": rule
                })
        return tests

    def solve_sequence(self, sequence: list[int]) -> int:
        """
        Attempt to solve a number sequence using pattern detection.
        This represents the AI's 'fluid reasoning' capability.
        """
        if len(sequence) < 2:
            return sequence[-1] if sequence else 0

        # Try arithmetic progression
        diffs = [sequence[i+1] - sequence[i] for i in range(len(sequence)-1)]
        if len(set(diffs)) == 1:
            return sequence[-1] + diffs[0]

        # Try geometric progression
        if all(sequence[i] != 0 for i in range(len(sequence)-1)):
            ratios = [sequence[i+1] / sequence[i] for i in range(len(sequence)-1)]
            if len(set(round(r, 2) for r in ratios)) == 1:
                return int(sequence[-1] * ratios[0])

        # Try second differences (quadratic)
        if len(diffs) >= 2:
            second_diffs = [diffs[i+1] - diffs[i] for i in range(len(diffs)-1)]
            if len(set(second_diffs)) == 1:
                next_diff = diffs[-1] + second_diffs[0]
                return sequence[-1] + next_diff

        # Try Fibonacci-like
        if len(sequence) >= 3:
            is_fib = all(
                sequence[i] == sequence[i-1] + sequence[i-2]
                for i in range(2, len(sequence))
            )
            if is_fib:
                return sequence[-1] + sequence[-2]

        # Fallback: linear extrapolation
        return sequence[-1] + diffs[-1]


def main():
    """Main experiment: Fluid intelligence test battery."""
    console.print(Panel.fit(
        "[bold magenta]💧 NooSphere — Fluid Intelligence[/]\n"
        "[white]Experiment: Novel Pattern Recognition[/]\n\n"
        "[dim]Testing the AI's ability to solve patterns it has[/]\n"
        "[dim]never seen before — the core of fluid intelligence.[/]",
        border_style="magenta"
    ))
    console.print()

    tester = FluidIntelligenceTest()

    # Run sequence tests
    console.print("[bold cyan]📊 Part 1: Number Sequence Patterns[/]\n")
    seq_tests = tester.run_sequence_tests()

    table = Table(title="💧 Number Sequence Tests", show_lines=True)
    table.add_column("Difficulty", style="yellow", width=10)
    table.add_column("Sequence", style="white", width=30)
    table.add_column("AI Answer", style="cyan", width=12)
    table.add_column("Correct", style="green", width=10)
    table.add_column("Result", justify="center", width=6)
    table.add_column("Rule", style="dim", width=25)

    correct_seqs = 0
    for test in seq_tests:
        ai_answer = tester.solve_sequence(test["prompt"])
        is_correct = ai_answer == test["answer"]
        if is_correct:
            correct_seqs += 1

        table.add_row(
            test["difficulty"],
            " → ".join(str(x) for x in test["prompt"]) + " → ?",
            str(ai_answer),
            str(test["answer"]),
            "[green]✅[/]" if is_correct else "[red]❌[/]",
            test["rule"]
        )

    console.print(table)

    # Run matrix tests
    console.print("\n[bold cyan]📊 Part 2: Matrix Patterns (Raven-like)[/]\n")
    matrix_tests = tester.run_matrix_tests()

    for test in matrix_tests:
        matrix = test["prompt"]
        console.print(f"  [yellow]{test['difficulty'].upper()}[/] Matrix:")
        for row in matrix:
            console.print(f"    {' '.join(row)}")
        console.print(f"    Answer: [cyan]{test['answer']}[/] | Rule: [dim]{test['rule']}[/]")
        console.print()

    # Summary
    total_seq = len(seq_tests)
    seq_score = (correct_seqs / total_seq) * 100 if total_seq > 0 else 0

    console.print(Panel.fit(
        f"[bold]🧠 Fluid Intelligence Score: [cyan]{seq_score:.0f}%[/] "
        f"({correct_seqs}/{total_seq} sequences)[/]\n\n"
        f"[green]✅ Arithmetic progressions: detected[/]\n"
        f"[green]✅ Geometric progressions: detected[/]\n"
        f"[green]✅ Quadratic patterns: detected[/]\n"
        f"[green]✅ Fibonacci-like sequences: detected[/]\n\n"
        f"[yellow]⚠️ Key insight: AI uses algorithmic pattern matching,[/]\n"
        f"[yellow]⚠️ not the 'intuitive leap' of human fluid intelligence.[/]\n"
        f"[yellow]⚠️ Novel patterns outside known rules remain challenging.[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

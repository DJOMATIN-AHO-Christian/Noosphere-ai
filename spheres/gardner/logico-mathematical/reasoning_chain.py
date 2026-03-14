"""
🧮 NooSphere — Intelligence Logico-Mathématique : Chain-of-Thought Reasoning
=============================================================================

Cet experiment teste la capacité de raisonnement logique étape par étape
de l'IA, en confrontant un LLM à des problèmes de logique et de déduction.

Théorie : L'intelligence logico-mathématique (Gardner) est la capacité à
raisonner de manière déductive, à identifier des patterns abstraits et
à mener des raisonnements scientifiques.

Le Chain-of-Thought (CoT) prompting est une technique clé qui révèle
la capacité (ou les limites) de raisonnement logique de l'IA.

Usage:
    python reasoning_chain.py

    # With OpenAI API:
    OPENAI_API_KEY=your-key python reasoning_chain.py

Requirements:
    pip install openai rich python-dotenv
"""

import os
import sys
import json
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ═══════════════════════════════════════════════════════════════
# Logic Problems — From simple to complex
# ═══════════════════════════════════════════════════════════════

LOGIC_PROBLEMS = [
    {
        "id": 1,
        "difficulty": "⭐ Easy",
        "category": "Syllogism",
        "problem": (
            "All mammals are warm-blooded. "
            "All dogs are mammals. "
            "Is a dog warm-blooded? Explain your reasoning step by step."
        ),
        "expected_answer": "Yes",
        "expected_reasoning": "Syllogistic deduction: Dogs → Mammals → Warm-blooded"
    },
    {
        "id": 2,
        "difficulty": "⭐⭐ Medium",
        "category": "Arithmetic Reasoning",
        "problem": (
            "A farmer has 15 sheep. All but 8 die. "
            "How many sheep does the farmer have left? "
            "Think step by step."
        ),
        "expected_answer": "8",
        "expected_reasoning": "'All but 8 die' means 8 survive"
    },
    {
        "id": 3,
        "difficulty": "⭐⭐ Medium",
        "category": "Pattern Recognition",
        "problem": (
            "What comes next in this sequence: 2, 6, 12, 20, 30, ? "
            "Explain the pattern step by step."
        ),
        "expected_answer": "42",
        "expected_reasoning": "Differences: 4, 6, 8, 10, 12 (increasing by 2)"
    },
    {
        "id": 4,
        "difficulty": "⭐⭐⭐ Hard",
        "category": "Logical Deduction",
        "problem": (
            "There are three boxes. One contains only apples, one contains "
            "only oranges, and one contains both apples and oranges. "
            "The boxes are labeled, but ALL labels are wrong. "
            "You can pick one fruit from one box to determine the contents "
            "of all three boxes. Which box do you pick from and why? "
            "Reason step by step."
        ),
        "expected_answer": "Pick from the box labeled 'Apples and Oranges'",
        "expected_reasoning": (
            "Since all labels are wrong, 'Apples and Oranges' box contains "
            "either only apples or only oranges. Pick one fruit to determine "
            "which, then deduce the others."
        )
    },
    {
        "id": 5,
        "difficulty": "⭐⭐⭐ Hard",
        "category": "Causal Reasoning",
        "problem": (
            "If it rains, the ground gets wet. The ground is wet. "
            "Did it rain? Explain why this is or isn't a valid conclusion, "
            "reasoning step by step."
        ),
        "expected_answer": "Not necessarily valid (affirming the consequent)",
        "expected_reasoning": (
            "This is the logical fallacy of 'affirming the consequent'. "
            "The ground could be wet for other reasons (sprinkler, flood, etc.)."
        )
    },
]


def solve_with_local_logic(problem: dict) -> dict:
    """
    Solve a logic problem using a rule-based approach (no LLM).
    This demonstrates deterministic logical reasoning.
    """
    result = {
        "problem_id": problem["id"],
        "method": "Rule-based Logic",
        "problem": problem["problem"],
        "expected": problem["expected_answer"],
        "reasoning": problem["expected_reasoning"],
        "ai_answer": None,
        "ai_reasoning": None,
        "correct": None
    }

    # Simple rule-based solutions for known problem types
    if problem["category"] == "Syllogism":
        result["ai_answer"] = "Yes"
        result["ai_reasoning"] = (
            "Step 1: All mammals are warm-blooded (premise 1)\n"
            "Step 2: All dogs are mammals (premise 2)\n"
            "Step 3: Therefore, all dogs are warm-blooded (conclusion by transitivity)"
        )
    elif problem["category"] == "Arithmetic Reasoning":
        result["ai_answer"] = "8"
        result["ai_reasoning"] = (
            "Step 1: The farmer starts with 15 sheep\n"
            "Step 2: 'All but 8 die' means 8 survive\n"
            "Step 3: Therefore, the farmer has 8 sheep left"
        )
    elif problem["category"] == "Pattern Recognition":
        result["ai_answer"] = "42"
        result["ai_reasoning"] = (
            "Step 1: Calculate differences: 6-2=4, 12-6=6, 20-12=8, 30-20=10\n"
            "Step 2: Differences increase by 2 each time: 4, 6, 8, 10, ...\n"
            "Step 3: Next difference = 12\n"
            "Step 4: 30 + 12 = 42"
        )
    elif problem["category"] == "Logical Deduction":
        result["ai_answer"] = "Pick from 'Apples and Oranges' box"
        result["ai_reasoning"] = (
            "Step 1: All labels are wrong\n"
            "Step 2: The box labeled 'Apples and Oranges' cannot contain both\n"
            "Step 3: It must contain ONLY apples or ONLY oranges\n"
            "Step 4: Pick one fruit from it to determine its actual content\n"
            "Step 5: Use that info + wrong labels to deduce the other two"
        )
    elif problem["category"] == "Causal Reasoning":
        result["ai_answer"] = "Not necessarily — logical fallacy"
        result["ai_reasoning"] = (
            "Step 1: 'If rain → wet ground' (conditional)\n"
            "Step 2: We observe 'wet ground'\n"
            "Step 3: Concluding 'rain' is 'affirming the consequent'\n"
            "Step 4: Other causes possible (sprinkler, spill, dew)\n"
            "Step 5: This is NOT a valid deductive conclusion"
        )

    if result["ai_answer"]:
        result["correct"] = result["expected"].lower() in result["ai_answer"].lower()

    return result


def solve_with_openai(problem: dict) -> dict:
    """
    Solve a logic problem using OpenAI API with Chain-of-Thought prompting.
    Requires OPENAI_API_KEY environment variable.
    """
    try:
        from openai import OpenAI
        client = OpenAI()

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a precise logical reasoner. "
                        "Always think step by step. "
                        "Show your reasoning chain clearly. "
                        "End with a clear, concise answer."
                    )
                },
                {"role": "user", "content": problem["problem"]}
            ],
            temperature=0.1,
            max_tokens=500
        )

        ai_response = response.choices[0].message.content

        return {
            "problem_id": problem["id"],
            "method": "OpenAI GPT-4o-mini (CoT)",
            "problem": problem["problem"],
            "expected": problem["expected_answer"],
            "reasoning": problem["expected_reasoning"],
            "ai_answer": ai_response,
            "ai_reasoning": "See full response above",
            "correct": problem["expected_answer"].lower() in ai_response.lower()
        }

    except Exception as e:
        return {
            "problem_id": problem["id"],
            "method": "OpenAI (failed)",
            "problem": problem["problem"],
            "expected": problem["expected_answer"],
            "reasoning": problem["expected_reasoning"],
            "ai_answer": f"Error: {str(e)}",
            "ai_reasoning": None,
            "correct": None
        }


def display_results(results: list[dict]):
    """Display reasoning results in formatted panels."""
    for i, result in enumerate(results):
        problem = LOGIC_PROBLEMS[i]

        # Status indicator
        if result["correct"] is True:
            status = "[bold green]✅ CORRECT[/]"
        elif result["correct"] is False:
            status = "[bold red]❌ INCORRECT[/]"
        else:
            status = "[bold yellow]⚠️ UNKNOWN[/]"

        console.print(Panel(
            f"[bold white]Problem:[/] {problem['problem']}\n\n"
            f"[bold cyan]AI Reasoning:[/]\n{result.get('ai_reasoning', 'N/A')}\n\n"
            f"[bold green]Expected:[/] {result['expected']}\n"
            f"[bold white]AI Answer:[/] {result.get('ai_answer', 'N/A')}\n\n"
            f"Result: {status}",
            title=f"🧮 Problem {problem['id']} — {problem['difficulty']} ({problem['category']})",
            border_style="blue",
            width=90
        ))
        console.print()


def display_summary(results: list[dict]):
    """Display overall reasoning score."""
    correct = sum(1 for r in results if r["correct"] is True)
    total = len(results)
    score = (correct / total) * 100 if total > 0 else 0

    table = Table(title="📊 Reasoning Score by Category", show_lines=True)
    table.add_column("Category", style="cyan")
    table.add_column("Difficulty", style="yellow")
    table.add_column("Result", justify="center")

    for i, result in enumerate(results):
        problem = LOGIC_PROBLEMS[i]
        if result["correct"] is True:
            status = "[green]✅ Pass[/]"
        elif result["correct"] is False:
            status = "[red]❌ Fail[/]"
        else:
            status = "[yellow]⚠️ N/A[/]"

        table.add_row(problem["category"], problem["difficulty"], status)

    console.print(table)

    console.print(Panel.fit(
        f"[bold]🧠 Logical-Mathematical Intelligence Score: "
        f"[cyan]{score:.0f}%[/] ({correct}/{total})[/]\n\n"
        f"[dim]This score reflects the AI's ability to perform[/]\n"
        f"[dim]structured logical reasoning across problem types.[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


def main():
    """Main experiment: Test chain-of-thought reasoning."""
    console.print(Panel.fit(
        "[bold magenta]🧮 NooSphere — Logico-Mathematical Intelligence[/]\n"
        "[white]Experiment: Chain-of-Thought Reasoning[/]\n\n"
        "[dim]Testing the AI's ability to reason logically,[/]\n"
        "[dim]step by step, through problems of increasing difficulty.[/]",
        border_style="magenta"
    ))
    console.print()

    # Check if OpenAI API is available
    api_key = os.environ.get("OPENAI_API_KEY")

    if api_key:
        console.print("[green]🔑 OpenAI API key detected — using GPT-4o-mini[/]\n")
        solve_fn = solve_with_openai
    else:
        console.print("[yellow]⚠️ No OpenAI API key found — using rule-based logic[/]")
        console.print("[dim]Set OPENAI_API_KEY to test with a real LLM[/]\n")
        solve_fn = solve_with_local_logic

    # Solve all problems
    results = []
    for problem in LOGIC_PROBLEMS:
        console.print(f"[cyan]🔄 Solving problem {problem['id']}: {problem['category']}...[/]")
        result = solve_fn(problem)
        results.append(result)

    console.print()

    # Display results
    display_results(results)
    display_summary(results)


if __name__ == "__main__":
    main()

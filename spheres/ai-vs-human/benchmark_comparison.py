"""
🤖🧠 NooSphere — AI vs Human : Matrice de Comparaison
======================================================

Cet experiment génère une matrice de comparaison multidimensionnelle
entre les capacités de l'IA et de l'intelligence humaine, couvrant
toutes les sphères étudiées dans NooSphere.

Usage:
    python benchmark_comparison.py

Requirements:
    pip install rich matplotlib numpy
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# Comprehensive capability ratings (0-10 scale)
CAPABILITY_MATRIX = {
    "Linguistic": {"human": 8, "ai": 9, "notes": "AI excels at text, struggles with deep nuance"},
    "Logico-Mathematical": {"human": 7, "ai": 8, "notes": "AI strong but makes subtle logical errors"},
    "Spatial/Visual": {"human": 8, "ai": 7, "notes": "AI good at recognition, weak at 3D understanding"},
    "Musical": {"human": 9, "ai": 4, "notes": "AI generates patterns, cannot appreciate music"},
    "Kinesthetic": {"human": 9, "ai": 3, "notes": "Robotics emerging but far from human dexterity"},
    "Interpersonal": {"human": 8, "ai": 4, "notes": "AI simulates empathy, no real understanding"},
    "Intrapersonal": {"human": 7, "ai": 1, "notes": "AI has no self-awareness or consciousness"},
    "Naturalist": {"human": 7, "ai": 6, "notes": "AI good at classification, no ecological intuition"},
    "Fluid Intelligence": {"human": 8, "ai": 5, "notes": "True novelty remains a challenge for AI"},
    "Crystallized Intelligence": {"human": 7, "ai": 10, "notes": "AI has superhuman knowledge breadth"},
    "Emotional Intelligence": {"human": 8, "ai": 3, "notes": "AI detects but doesn't feel emotions"},
    "Social Intelligence": {"human": 8, "ai": 3, "notes": "No genuine social understanding"},
    "Practical Intelligence": {"human": 8, "ai": 5, "notes": "AI agents improving but limited"},
    "Creativity": {"human": 9, "ai": 5, "notes": "AI combines, humans create from nothing"},
    "Consciousness": {"human": 10, "ai": 0, "notes": "AI has no subjective experience"},
    "Learning Efficiency": {"human": 9, "ai": 3, "notes": "Humans learn from few examples"},
    "Processing Speed": {"human": 3, "ai": 10, "notes": "AI vastly faster at computation"},
    "Memory Capacity": {"human": 5, "ai": 10, "notes": "AI has perfect, unlimited memory"},
    "Energy Efficiency": {"human": 10, "ai": 2, "notes": "Brain: 20W vs Data center: MW"},
    "Adaptability": {"human": 9, "ai": 4, "notes": "Humans adapt to any situation"},
}


def generate_comparison_table():
    """Generate the full capability comparison table."""
    table = Table(
        title="🤖🧠 AI vs Human Intelligence — Capability Matrix",
        show_lines=True,
        title_style="bold magenta"
    )
    table.add_column("Capability", style="cyan", width=25)
    table.add_column("🧠 Human", justify="center", width=10)
    table.add_column("🤖 AI", justify="center", width=10)
    table.add_column("Gap", justify="center", width=8)
    table.add_column("Winner", justify="center", width=8)
    table.add_column("Notes", style="dim", width=40)

    human_total = 0
    ai_total = 0

    for capability, scores in CAPABILITY_MATRIX.items():
        human = scores["human"]
        ai = scores["ai"]
        gap = ai - human

        human_total += human
        ai_total += ai

        # Visual bars
        human_bar = "█" * human + "░" * (10 - human)
        ai_bar = "█" * ai + "░" * (10 - ai)

        # Winner
        if human > ai:
            winner = "[bold green]🧠[/]"
        elif ai > human:
            winner = "[bold blue]🤖[/]"
        else:
            winner = "[yellow]🤝[/]"

        # Gap color
        if gap > 0:
            gap_str = f"[blue]+{gap}[/]"
        elif gap < 0:
            gap_str = f"[green]{gap}[/]"
        else:
            gap_str = "[yellow]0[/]"

        table.add_row(
            capability,
            f"[green]{human_bar}[/] {human}",
            f"[blue]{ai_bar}[/] {ai}",
            gap_str,
            winner,
            scores["notes"]
        )

    # Totals
    table.add_section()
    total_max = len(CAPABILITY_MATRIX) * 10
    table.add_row(
        "[bold]TOTAL[/]",
        f"[bold green]{human_total}/{total_max}[/]",
        f"[bold blue]{ai_total}/{total_max}[/]",
        f"[bold]{ai_total - human_total:+d}[/]",
        "[bold green]🧠[/]" if human_total > ai_total else "[bold blue]🤖[/]",
        ""
    )

    console.print(table)
    return human_total, ai_total


def generate_category_summary():
    """Summarize by intelligence category."""
    categories = {
        "Analytical": ["Linguistic", "Logico-Mathematical", "Fluid Intelligence", "Crystallized Intelligence"],
        "Creative": ["Spatial/Visual", "Musical", "Creativity"],
        "Physical": ["Kinesthetic", "Energy Efficiency"],
        "Social/Emotional": ["Interpersonal", "Intrapersonal", "Emotional Intelligence", "Social Intelligence"],
        "Computational": ["Processing Speed", "Memory Capacity", "Learning Efficiency"],
        "Meta-Cognitive": ["Consciousness", "Adaptability", "Practical Intelligence"],
    }

    table = Table(title="📊 Summary by Intelligence Category", show_lines=True)
    table.add_column("Category", style="cyan", width=20)
    table.add_column("🧠 Human Avg", justify="center", style="green")
    table.add_column("🤖 AI Avg", justify="center", style="blue")
    table.add_column("Advantage", justify="center", width=15)

    for cat_name, capabilities in categories.items():
        h_avg = sum(CAPABILITY_MATRIX[c]["human"] for c in capabilities) / len(capabilities)
        a_avg = sum(CAPABILITY_MATRIX[c]["ai"] for c in capabilities) / len(capabilities)

        if h_avg > a_avg:
            advantage = f"[green]🧠 Human (+{h_avg-a_avg:.1f})[/]"
        elif a_avg > h_avg:
            advantage = f"[blue]🤖 AI (+{a_avg-h_avg:.1f})[/]"
        else:
            advantage = "[yellow]🤝 Tied[/]"

        table.add_row(cat_name, f"{h_avg:.1f}/10", f"{a_avg:.1f}/10", advantage)

    console.print(table)


def save_radar_chart():
    """Generate and save a radar chart comparing human vs AI intelligence."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np

        # Select key capabilities for radar chart
        radar_caps = [
            "Linguistic", "Logico-Mathematical", "Spatial/Visual",
            "Musical", "Kinesthetic", "Interpersonal",
            "Emotional Intelligence", "Creativity",
            "Consciousness", "Processing Speed"
        ]

        human_values = [CAPABILITY_MATRIX[c]["human"] for c in radar_caps]
        ai_values = [CAPABILITY_MATRIX[c]["ai"] for c in radar_caps]

        # Close the polygon
        human_values += human_values[:1]
        ai_values += ai_values[:1]

        angles = np.linspace(0, 2 * np.pi, len(radar_caps), endpoint=False).tolist()
        angles += angles[:1]

        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(polar=True))

        ax.fill(angles, human_values, color="#00B894", alpha=0.25)
        ax.plot(angles, human_values, "o-", color="#00B894", linewidth=2, label="🧠 Human")

        ax.fill(angles, ai_values, color="#6C5CE7", alpha=0.25)
        ax.plot(angles, ai_values, "o-", color="#6C5CE7", linewidth=2, label="🤖 AI")

        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(radar_caps, size=9)
        ax.set_ylim(0, 10)
        ax.set_title("NooSphere — Human vs AI Intelligence Radar", size=14, fontweight="bold", pad=20)
        ax.legend(loc="upper right", bbox_to_anchor=(1.15, 1.1))

        plt.tight_layout()
        plt.savefig("ai_vs_human_radar.png", dpi=150, bbox_inches="tight")
        console.print("\n[green]📸 Saved radar chart to ai_vs_human_radar.png[/]")

    except ImportError:
        console.print("[yellow]⚠️ matplotlib not available — skipping radar chart[/]")


def main():
    """Main experiment: AI vs Human intelligence comparison."""
    console.print(Panel.fit(
        "[bold magenta]🤖🧠 NooSphere — AI vs Human Intelligence[/]\n"
        "[white]Experiment: Multi-dimensional Capability Matrix[/]\n\n"
        "[dim]A comprehensive comparison across 20 dimensions[/]\n"
        "[dim]of intelligence — from consciousness to computation.[/]",
        border_style="magenta"
    ))
    console.print()

    human_total, ai_total = generate_comparison_table()
    console.print()
    generate_category_summary()
    save_radar_chart()

    console.print(Panel.fit(
        f"[bold]🏆 Overall Score[/]\n\n"
        f"[green]🧠 Human: {human_total}/200 ({human_total/200*100:.0f}%)[/]\n"
        f"[blue]🤖 AI:    {ai_total}/200 ({ai_total/200*100:.0f}%)[/]\n\n"
        f"[bold]Conclusion:[/]\n"
        f"[white]Humans excel at consciousness, creativity, adaptability,[/]\n"
        f"[white]and social/emotional intelligence. AI dominates in speed,[/]\n"
        f"[white]memory, and crystallized knowledge. Together, they form[/]\n"
        f"[white]a complementary intelligence that exceeds both alone.[/]",
        border_style="cyan",
        title="📊 Final Assessment"
    ))


if __name__ == "__main__":
    main()

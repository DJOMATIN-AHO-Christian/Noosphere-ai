"""
📊 NooSphere — Visualization Utilities
========================================

Helper functions for generating charts and visualizations
used across experiments.

Usage:
    from utils.visualization import create_radar_chart, create_bar_chart
"""


def create_radar_chart(
    labels: list[str],
    values: list[float],
    title: str = "Intelligence Profile",
    filename: str = "radar_chart.png",
    color: str = "#6C5CE7",
    max_value: float = 10.0
) -> str:
    """
    Create a radar/spider chart for intelligence profiles.

    Args:
        labels: Category labels
        values: Corresponding values
        title: Chart title
        filename: Output file path
        color: Fill color (hex)
        max_value: Maximum value on each axis

    Returns:
        Path to the saved chart
    """
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np

        # Close the polygon
        values_closed = values + values[:1]
        angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
        angles += angles[:1]

        fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))

        ax.fill(angles, values_closed, color=color, alpha=0.25)
        ax.plot(angles, values_closed, "o-", color=color, linewidth=2)

        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(labels, size=9)
        ax.set_ylim(0, max_value)
        ax.set_title(title, size=14, fontweight="bold", pad=20)

        plt.tight_layout()
        plt.savefig(filename, dpi=150, bbox_inches="tight")
        plt.close()

        return filename
    except ImportError:
        return ""


def create_bar_chart(
    labels: list[str],
    values: list[float],
    title: str = "Scores",
    filename: str = "bar_chart.png",
    colors: list[str] | None = None
) -> str:
    """
    Create a horizontal bar chart.

    Args:
        labels: Bar labels
        values: Bar values
        title: Chart title
        filename: Output file path
        colors: Optional list of colors per bar

    Returns:
        Path to the saved chart
    """
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        if colors is None:
            colors = ["#6C5CE7"] * len(labels)

        fig, ax = plt.subplots(figsize=(10, len(labels) * 0.6 + 2))

        bars = ax.barh(labels, values, color=colors, height=0.6)
        ax.set_xlabel("Score")
        ax.set_title(title, fontweight="bold")
        ax.set_xlim(0, max(values) * 1.1 if values else 10)

        # Add value labels
        for bar, val in zip(bars, values):
            ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
                   f"{val:.1f}", va="center", fontsize=9)

        plt.tight_layout()
        plt.savefig(filename, dpi=150, bbox_inches="tight")
        plt.close()

        return filename
    except ImportError:
        return ""


def print_ascii_bar(label: str, value: float, max_value: float = 10.0, width: int = 30) -> str:
    """
    Generate an ASCII bar for terminal display.

    Args:
        label: Label for the bar
        value: Current value
        max_value: Maximum possible value
        width: Width of the bar in characters

    Returns:
        Formatted ASCII bar string
    """
    filled = int((value / max_value) * width)
    bar = "█" * filled + "░" * (width - filled)
    return f"{label:>20s} [{bar}] {value:.1f}/{max_value:.0f}"

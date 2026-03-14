"""
🧘 NooSphere — Intelligence Intrapersonnelle : Agent Auto-Réflexif
===================================================================

Cet experiment simule l'intelligence intrapersonnelle en créant un
agent IA capable de s'auto-évaluer, d'identifier ses faiblesses,
et d'ajuster sa stratégie en conséquence.

Théorie : L'intelligence intrapersonnelle (Gardner) est la capacité à
se connaître soi-même. En IA, cela se traduit par la métacognition :
un système qui analyse ses propres performances et s'adapte.

Usage:
    python self_reflection.py

Requirements:
    pip install rich
"""

import random
from dataclasses import dataclass, field
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


@dataclass
class CognitiveProfile:
    """Represents the agent's self-assessed cognitive profile."""
    strengths: list[str] = field(default_factory=list)
    weaknesses: list[str] = field(default_factory=list)
    confidence: float = 0.5  # 0.0 to 1.0
    learning_rate: float = 0.1
    adaptability: float = 0.5


@dataclass
class TaskResult:
    """Result of a single task attempt."""
    task_type: str
    difficulty: str
    success: bool
    score: float
    time_taken: float
    reflection: str


class SelfReflectiveAgent:
    """
    An agent that maintains a model of itself and adapts based on
    self-reflection after each task.
    """

    def __init__(self, name: str):
        self.name = name
        self.profile = CognitiveProfile()
        self.task_history: list[TaskResult] = []
        self.performance_by_type: dict[str, list[float]] = {}
        self.strategy = "balanced"  # balanced, cautious, aggressive
        self.total_score = 0.0

    def attempt_task(self, task_type: str, difficulty: str) -> TaskResult:
        """
        Attempt a task and return the result.
        Success probability depends on the agent's profile and past performance.
        """
        # Base difficulty modifier
        diff_modifier = {"easy": 0.3, "medium": 0.0, "hard": -0.3}
        base_prob = 0.5 + diff_modifier.get(difficulty, 0)

        # Adjust based on past performance in this type
        if task_type in self.performance_by_type:
            past_scores = self.performance_by_type[task_type]
            avg_past = sum(past_scores) / len(past_scores)
            base_prob += (avg_past - 0.5) * 0.3  # Learn from experience

        # Strategy adjustment
        if self.strategy == "cautious":
            base_prob += 0.1  # More careful = slightly better success
        elif self.strategy == "aggressive":
            base_prob -= 0.05  # Higher risk

        # Confidence adjustment
        base_prob += (self.profile.confidence - 0.5) * 0.1

        # Clamp probability
        success_prob = max(0.1, min(0.95, base_prob))

        # Attempt the task
        score = random.random()
        success = score < success_prob
        actual_score = min(1.0, score * 1.5) if success else max(0.0, score * 0.5)

        result = TaskResult(
            task_type=task_type,
            difficulty=difficulty,
            success=success,
            score=actual_score,
            time_taken=random.uniform(1.0, 10.0),
            reflection=""
        )

        # Self-reflection
        result.reflection = self._reflect(result)

        # Update internal model
        self._update_self_model(result)

        self.task_history.append(result)
        self.total_score += actual_score

        return result

    def _reflect(self, result: TaskResult) -> str:
        """
        Generate a self-reflection based on the task result.
        This is the core of intrapersonal intelligence.
        """
        reflections = []

        if result.success:
            if result.score > 0.8:
                reflections.append(f"Excellent performance on {result.task_type}. This is a strength.")
            else:
                reflections.append(f"Completed {result.task_type}, but room for improvement.")
        else:
            reflections.append(f"Failed {result.task_type} ({result.difficulty}). Need to analyze why.")

            # Check if this is a pattern
            if result.task_type in self.performance_by_type:
                past = self.performance_by_type[result.task_type]
                if len(past) >= 2 and sum(past[-2:]) / 2 < 0.4:
                    reflections.append(f"Pattern detected: consistently weak at {result.task_type}.")
                    reflections.append("Consider adjusting strategy or seeking help.")

        # Confidence calibration
        recent_scores = [r.score for r in self.task_history[-5:]] if self.task_history else []
        if recent_scores:
            recent_avg = sum(recent_scores) / len(recent_scores)
            if recent_avg > 0.7 and self.profile.confidence < 0.7:
                reflections.append("Self-assessment: underestimating abilities. Increasing confidence.")
            elif recent_avg < 0.3 and self.profile.confidence > 0.5:
                reflections.append("Self-assessment: overestimating abilities. Adjusting expectations.")

        return " | ".join(reflections)

    def _update_self_model(self, result: TaskResult):
        """Update the agent's self-model based on the latest result."""
        # Track performance by type
        if result.task_type not in self.performance_by_type:
            self.performance_by_type[result.task_type] = []
        self.performance_by_type[result.task_type].append(result.score)

        # Update confidence
        if result.success:
            self.profile.confidence = min(1.0, self.profile.confidence + 0.05)
        else:
            self.profile.confidence = max(0.0, self.profile.confidence - 0.03)

        # Update strengths and weaknesses
        for task_type, scores in self.performance_by_type.items():
            avg = sum(scores) / len(scores)
            if avg > 0.65 and task_type not in self.profile.strengths:
                self.profile.strengths.append(task_type)
                if task_type in self.profile.weaknesses:
                    self.profile.weaknesses.remove(task_type)
            elif avg < 0.35 and task_type not in self.profile.weaknesses:
                self.profile.weaknesses.append(task_type)
                if task_type in self.profile.strengths:
                    self.profile.strengths.remove(task_type)

        # Adapt strategy every 5 tasks
        if len(self.task_history) % 5 == 0 and self.task_history:
            recent = [r.score for r in self.task_history[-5:]]
            avg_recent = sum(recent) / len(recent)
            if avg_recent < 0.3:
                self.strategy = "cautious"
            elif avg_recent > 0.7:
                self.strategy = "aggressive"
            else:
                self.strategy = "balanced"

    def generate_self_report(self) -> str:
        """Generate a comprehensive self-assessment report."""
        report_lines = [
            f"Agent: {self.name}",
            f"Total tasks attempted: {len(self.task_history)}",
            f"Total score: {self.total_score:.1f}",
            f"Current confidence: {self.profile.confidence:.2f}",
            f"Current strategy: {self.strategy}",
            f"Identified strengths: {', '.join(self.profile.strengths) or 'None yet'}",
            f"Identified weaknesses: {', '.join(self.profile.weaknesses) or 'None yet'}",
        ]

        if self.performance_by_type:
            report_lines.append("\nPerformance by type:")
            for task_type, scores in self.performance_by_type.items():
                avg = sum(scores) / len(scores)
                report_lines.append(f"  {task_type}: avg={avg:.2f} ({len(scores)} attempts)")

        return "\n".join(report_lines)


def main():
    """Main experiment: Self-reflective agent performing diverse tasks."""
    console.print(Panel.fit(
        "[bold magenta]🧘 NooSphere — Intrapersonal Intelligence[/]\n"
        "[white]Experiment: Self-Reflective AI Agent[/]\n\n"
        "[dim]An agent that evaluates its own performance,[/]\n"
        "[dim]identifies patterns, and adapts its strategy.[/]",
        border_style="magenta"
    ))
    console.print()

    agent = SelfReflectiveAgent("Socrates")

    # Task types to attempt
    task_types = ["logic", "language", "spatial", "social", "creative"]
    difficulties = ["easy", "medium", "hard"]

    console.print("[bold cyan]🔄 Running 20 tasks with self-reflection...[/]\n")

    # Run 20 tasks
    for i in range(20):
        task_type = random.choice(task_types)
        difficulty = random.choice(difficulties)

        result = agent.attempt_task(task_type, difficulty)

        status = "[green]✅[/]" if result.success else "[red]❌[/]"
        console.print(
            f"  Round {i+1:2d}: {status} {result.task_type:8s} "
            f"({result.difficulty:6s}) — Score: {result.score:.2f} "
            f"| 🪞 {result.reflection[:60]}..."
        )

    # Display results
    console.print()

    # Self-Report
    console.print(Panel(
        agent.generate_self_report(),
        title="📋 Agent Self-Assessment Report",
        border_style="cyan",
        width=70
    ))

    # Performance table
    table = Table(title="📊 Performance by Task Type", show_lines=True)
    table.add_column("Task Type", style="cyan")
    table.add_column("Attempts", justify="center")
    table.add_column("Avg Score", style="green", justify="center")
    table.add_column("Assessment", style="white")

    for task_type, scores in agent.performance_by_type.items():
        avg = sum(scores) / len(scores)
        if avg > 0.65:
            assessment = "[green]💪 Strength[/]"
        elif avg < 0.35:
            assessment = "[red]⚠️ Weakness[/]"
        else:
            assessment = "[yellow]📊 Average[/]"

        table.add_row(
            task_type,
            str(len(scores)),
            f"{avg:.2f}",
            assessment
        )

    console.print(table)

    console.print(Panel.fit(
        "[bold]🧠 Intrapersonal Intelligence Assessment[/]\n\n"
        "[green]✅ Self-evaluation: Agent tracks its own performance[/]\n"
        "[green]✅ Pattern recognition: Identifies strengths & weaknesses[/]\n"
        "[green]✅ Strategy adaptation: Adjusts approach based on results[/]\n"
        "[green]✅ Confidence calibration: Updates self-belief accurately[/]\n\n"
        "[yellow]⚠️ Fundamental AI limitation: No genuine self-awareness[/]\n"
        "[yellow]⚠️ No subjective experience or existential reflection[/]\n"
        "[yellow]⚠️ 'Self-knowledge' is statistical, not phenomenological[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

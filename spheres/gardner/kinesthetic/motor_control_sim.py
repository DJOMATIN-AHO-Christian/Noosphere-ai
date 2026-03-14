"""
🏃 NooSphere — Intelligence Kinesthésique : Contrôle Moteur Simulé
==================================================================

Cet experiment simule l'intelligence kinesthésique en modélisant un
bras robotique 2D qui apprend à atteindre une cible via un algorithme
d'optimisation simple (gradient descent sur les angles des articulations).

Théorie : L'intelligence kinesthésique (Gardner) est la capacité à
utiliser son corps de manière habile et coordonnée. En IA, cela se
traduit par la robotique et le contrôle moteur.

Usage:
    python motor_control_sim.py

Requirements:
    pip install numpy matplotlib rich
"""

import numpy as np
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress

console = Console()


class RoboticArm2D:
    """
    A simple 2D robotic arm with N segments.

    Each segment has:
    - A length (fixed)
    - An angle (relative to the previous segment)

    The arm uses forward kinematics to compute end-effector position
    and inverse kinematics (gradient descent) to reach a target.
    """

    def __init__(self, segment_lengths: list[float]):
        self.segment_lengths = np.array(segment_lengths)
        self.num_segments = len(segment_lengths)
        self.angles = np.zeros(self.num_segments)  # All segments start at 0

    def forward_kinematics(self) -> tuple[np.ndarray, np.ndarray]:
        """
        Compute the (x, y) positions of all joints and the end-effector.

        Returns:
            Tuple of (x_positions, y_positions) arrays
        """
        x = np.zeros(self.num_segments + 1)
        y = np.zeros(self.num_segments + 1)

        cumulative_angle = 0
        for i in range(self.num_segments):
            cumulative_angle += self.angles[i]
            x[i + 1] = x[i] + self.segment_lengths[i] * np.cos(cumulative_angle)
            y[i + 1] = y[i] + self.segment_lengths[i] * np.sin(cumulative_angle)

        return x, y

    def end_effector_position(self) -> tuple[float, float]:
        """Get the (x, y) position of the end-effector (tip of last segment)."""
        x, y = self.forward_kinematics()
        return float(x[-1]), float(y[-1])

    def distance_to_target(self, target: tuple[float, float]) -> float:
        """Compute Euclidean distance from end-effector to target."""
        ex, ey = self.end_effector_position()
        return np.sqrt((ex - target[0])**2 + (ey - target[1])**2)

    def reach_target(
        self,
        target: tuple[float, float],
        learning_rate: float = 0.01,
        max_iterations: int = 1000,
        tolerance: float = 0.01
    ) -> list[dict]:
        """
        Use gradient descent to adjust angles to reach the target.

        Returns:
            History of iterations with distance and angles
        """
        history = []

        for iteration in range(max_iterations):
            distance = self.distance_to_target(target)

            history.append({
                "iteration": iteration,
                "distance": distance,
                "angles": self.angles.copy(),
                "position": self.end_effector_position()
            })

            if distance < tolerance:
                break

            # Numerical gradient for each angle
            gradient = np.zeros(self.num_segments)
            for i in range(self.num_segments):
                # Perturb angle i
                delta = 0.001
                self.angles[i] += delta
                d_plus = self.distance_to_target(target)
                self.angles[i] -= 2 * delta
                d_minus = self.distance_to_target(target)
                self.angles[i] += delta  # Reset

                gradient[i] = (d_plus - d_minus) / (2 * delta)

            # Update angles
            self.angles -= learning_rate * gradient

        return history


def run_reaching_experiment():
    """Run the reaching experiment with different arm configurations."""
    console.print("[bold cyan]🦾 Part 1: Target Reaching Task[/]\n")

    experiments = [
        {
            "name": "Simple 2-Segment Arm",
            "segments": [1.0, 1.0],
            "target": (1.5, 0.5),
            "description": "Basic arm, close target"
        },
        {
            "name": "3-Segment Arm",
            "segments": [1.0, 0.8, 0.5],
            "target": (1.0, 1.5),
            "description": "More dexterous arm"
        },
        {
            "name": "5-Segment Arm (Dexterous)",
            "segments": [0.5, 0.5, 0.4, 0.3, 0.3],
            "target": (0.8, 1.2),
            "description": "Highly articulated, like a human arm"
        },
        {
            "name": "2-Segment — Far Target",
            "segments": [1.0, 1.0],
            "target": (1.9, 0.1),
            "description": "Near the limit of reach"
        },
    ]

    table = Table(title="🦾 Reaching Task Results", show_lines=True)
    table.add_column("Configuration", style="cyan", width=28)
    table.add_column("Target", style="white", width=12)
    table.add_column("Final Pos", style="green", width=14)
    table.add_column("Distance", style="yellow", width=10)
    table.add_column("Iterations", style="dim", width=10)
    table.add_column("Status", justify="center", width=8)

    for exp in experiments:
        arm = RoboticArm2D(exp["segments"])
        history = arm.reach_target(
            target=exp["target"],
            learning_rate=0.05,
            max_iterations=2000,
            tolerance=0.01
        )

        last = history[-1]
        final_distance = last["distance"]
        success = final_distance < 0.05

        table.add_row(
            exp["name"],
            f"({exp['target'][0]}, {exp['target'][1]})",
            f"({last['position'][0]:.2f}, {last['position'][1]:.2f})",
            f"{final_distance:.4f}",
            str(last["iteration"]),
            "[green]✅[/]" if success else "[yellow]⚠️[/]"
        )

    console.print(table)
    return experiments


def run_precision_test():
    """Test fine motor control precision."""
    console.print("\n[bold cyan]🎯 Part 2: Precision Test[/]\n")

    arm = RoboticArm2D([1.0, 0.8, 0.5])

    # Series of close targets — tests fine motor control
    targets = [
        (1.0, 1.0),
        (1.1, 1.0),
        (1.0, 1.1),
        (0.9, 1.0),
        (1.0, 0.9),
    ]

    table = Table(title="🎯 Precision Movement Test", show_lines=True)
    table.add_column("#", style="dim", width=3)
    table.add_column("Target", style="cyan", width=14)
    table.add_column("Achieved", style="green", width=14)
    table.add_column("Error (mm equiv)", style="yellow", width=16)

    total_error = 0
    for i, target in enumerate(targets):
        arm.angles = np.zeros(arm.num_segments)  # Reset
        history = arm.reach_target(target, learning_rate=0.05, max_iterations=3000, tolerance=0.001)
        last = history[-1]
        error = last["distance"] * 1000  # Convert to "mm equivalent"
        total_error += error

        table.add_row(
            str(i + 1),
            f"({target[0]:.1f}, {target[1]:.1f})",
            f"({last['position'][0]:.3f}, {last['position'][1]:.3f})",
            f"{error:.2f}"
        )

    console.print(table)
    avg_error = total_error / len(targets)
    console.print(f"\n  [bold]Average precision error: {avg_error:.2f} mm equivalent[/]")


def save_visualization(arm: RoboticArm2D, target: tuple, history: list[dict]):
    """Save a visualization of the arm reaching the target."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        fig.suptitle("NooSphere — Kinesthetic Intelligence: Motor Control", fontsize=14, fontweight="bold")

        # Plot 1: Arm configuration
        ax1 = axes[0]
        x, y = arm.forward_kinematics()
        ax1.plot(x, y, "o-", color="#6C5CE7", linewidth=3, markersize=10, label="Arm")
        ax1.plot(*target, "r*", markersize=20, label="Target")
        ax1.set_title("Final Arm Configuration")
        ax1.set_xlabel("X")
        ax1.set_ylabel("Y")
        ax1.set_aspect("equal")
        ax1.grid(True, alpha=0.3)
        ax1.legend()

        # Plot 2: Distance over iterations
        ax2 = axes[1]
        distances = [h["distance"] for h in history]
        ax2.plot(distances, color="#00B894", linewidth=2)
        ax2.set_title("Distance to Target over Iterations")
        ax2.set_xlabel("Iteration")
        ax2.set_ylabel("Distance")
        ax2.set_yscale("log")
        ax2.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig("motor_control_output.png", dpi=150, bbox_inches="tight")
        console.print("\n[green]📸 Saved visualization to motor_control_output.png[/]")

    except ImportError:
        console.print("[yellow]⚠️ matplotlib not available — skipping visualization[/]")


def main():
    """Main experiment: Motor control simulation."""
    console.print(Panel.fit(
        "[bold magenta]🏃 NooSphere — Kinesthetic Intelligence[/]\n"
        "[white]Experiment: Motor Control Simulation[/]\n\n"
        "[dim]Simulating a robotic arm learning to reach targets,[/]\n"
        "[dim]demonstrating the AI analogue of physical coordination.[/]",
        border_style="magenta"
    ))
    console.print()

    run_reaching_experiment()
    run_precision_test()

    # Save visualization for the 3-segment arm
    arm = RoboticArm2D([1.0, 0.8, 0.5])
    target = (1.0, 1.5)
    history = arm.reach_target(target, learning_rate=0.05, max_iterations=2000)
    save_visualization(arm, target, history)

    console.print(Panel.fit(
        "[bold]🧠 Kinesthetic Intelligence Assessment[/]\n\n"
        "[green]✅ Target reaching: gradient-based inverse kinematics[/]\n"
        "[green]✅ Fine motor control: precision movement to nearby targets[/]\n"
        "[green]✅ Multi-segment coordination: complex joint angle optimization[/]\n\n"
        "[yellow]⚠️ AI limitation: No proprioception or body awareness[/]\n"
        "[yellow]⚠️ AI limitation: No physical embodiment feedback[/]\n"
        "[yellow]⚠️ AI limitation: Cannot express emotions through movement[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

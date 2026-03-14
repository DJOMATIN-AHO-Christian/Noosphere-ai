"""
🤖 NooSphere — AI Agent Autonome
=================================

Cet experiment démontre un agent IA autonome capable de :
1. Analyser un problème
2. Planifier une solution
3. Exécuter les étapes
4. Évaluer les résultats

C'est une démonstration de l'intelligence artificielle "pratique".

Usage:
    python ai_agent_demo.py

Requirements:
    pip install rich
"""

import time
from dataclasses import dataclass, field
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.tree import Tree

console = Console()


@dataclass
class AgentState:
    """Internal state of the autonomous agent."""
    goal: str = ""
    plan: list[str] = field(default_factory=list)
    completed_steps: list[str] = field(default_factory=list)
    knowledge_base: dict = field(default_factory=dict)
    confidence: float = 0.5
    iteration: int = 0


class AutonomousAgent:
    """
    An autonomous AI agent that reasons, plans, and executes.

    This demonstrates the key components of AI agency:
    - Perception (understanding the problem)
    - Reasoning (planning a solution)
    - Action (executing the plan)
    - Reflection (evaluating results)
    """

    def __init__(self, name: str):
        self.name = name
        self.state = AgentState()
        self.log: list[dict] = []

    def perceive(self, problem: str) -> dict:
        """
        Phase 1: PERCEPTION — Analyze and understand the problem.
        """
        self.state.goal = problem

        analysis = {
            "problem": problem,
            "complexity": self._assess_complexity(problem),
            "domain": self._identify_domain(problem),
            "key_entities": self._extract_entities(problem),
            "constraints": self._identify_constraints(problem)
        }

        self._log_action("PERCEIVE", f"Analyzed problem: {analysis['domain']} domain, "
                                     f"complexity: {analysis['complexity']}")
        return analysis

    def reason(self, analysis: dict) -> list[str]:
        """
        Phase 2: REASONING — Create a step-by-step plan.
        """
        plan = []

        # Generate plan based on domain
        if analysis["domain"] == "data_analysis":
            plan = [
                "1. Collect and validate input data",
                "2. Clean and preprocess data",
                "3. Perform statistical analysis",
                "4. Generate visualizations",
                "5. Summarize findings",
            ]
        elif analysis["domain"] == "problem_solving":
            plan = [
                "1. Decompose problem into sub-problems",
                "2. Research relevant approaches",
                "3. Select optimal strategy",
                "4. Implement solution step by step",
                "5. Verify correctness",
            ]
        elif analysis["domain"] == "research":
            plan = [
                "1. Define research question",
                "2. Gather relevant sources",
                "3. Analyze and synthesize information",
                "4. Form conclusions",
                "5. Document findings",
            ]
        else:
            plan = [
                "1. Understand requirements",
                "2. Break down into tasks",
                "3. Execute each task",
                "4. Validate results",
                "5. Report outcomes",
            ]

        self.state.plan = plan
        self._log_action("REASON", f"Generated {len(plan)}-step plan")
        return plan

    def act(self, plan: list[str]) -> list[dict]:
        """
        Phase 3: ACTION — Execute the plan step by step.
        """
        execution_results = []

        for step in plan:
            self.state.iteration += 1

            # Simulate execution
            result = {
                "step": step,
                "status": "completed",
                "output": f"Successfully executed: {step}",
                "time": 0.5
            }

            # Simulate occasional difficulties
            if "research" in step.lower() or "analyze" in step.lower():
                result["output"] += " (deep analysis performed)"
                result["time"] = 1.5

            self.state.completed_steps.append(step)
            execution_results.append(result)
            self._log_action("ACT", f"Executed step: {step[:40]}...")

        return execution_results

    def reflect(self, execution_results: list[dict]) -> dict:
        """
        Phase 4: REFLECTION — Evaluate results and learn.
        """
        total_steps = len(execution_results)
        successful = sum(1 for r in execution_results if r["status"] == "completed")
        total_time = sum(r["time"] for r in execution_results)

        reflection = {
            "success_rate": successful / total_steps if total_steps > 0 else 0,
            "total_time": total_time,
            "steps_completed": successful,
            "steps_total": total_steps,
            "lessons_learned": [],
            "confidence_update": 0
        }

        # Generate lessons learned
        if reflection["success_rate"] == 1.0:
            reflection["lessons_learned"].append("All steps completed successfully — plan was well-structured")
            reflection["confidence_update"] = 0.1
        elif reflection["success_rate"] > 0.7:
            reflection["lessons_learned"].append("Most steps succeeded — minor adjustments needed")
            reflection["confidence_update"] = 0.05
        else:
            reflection["lessons_learned"].append("Significant issues encountered — plan needs revision")
            reflection["confidence_update"] = -0.1

        self.state.confidence += reflection["confidence_update"]
        self.state.confidence = max(0.0, min(1.0, self.state.confidence))

        self._log_action("REFLECT", f"Success rate: {reflection['success_rate']:.0%}, "
                                    f"confidence: {self.state.confidence:.2f}")

        return reflection

    def _assess_complexity(self, problem: str) -> str:
        word_count = len(problem.split())
        if word_count < 10:
            return "low"
        elif word_count < 30:
            return "medium"
        else:
            return "high"

    def _identify_domain(self, problem: str) -> str:
        keywords = {
            "data_analysis": ["data", "analyze", "statistics", "numbers", "chart"],
            "problem_solving": ["solve", "fix", "debug", "optimize", "build"],
            "research": ["research", "study", "explore", "investigate", "understand"],
        }
        problem_lower = problem.lower()
        for domain, words in keywords.items():
            if any(w in problem_lower for w in words):
                return domain
        return "general"

    def _extract_entities(self, problem: str) -> list[str]:
        words = problem.split()
        return [w for w in words if w[0].isupper() and len(w) > 2][:5]

    def _identify_constraints(self, problem: str) -> list[str]:
        constraints = []
        if "fast" in problem.lower() or "quick" in problem.lower():
            constraints.append("Time-constrained")
        if "accurate" in problem.lower() or "precise" in problem.lower():
            constraints.append("Accuracy-critical")
        return constraints or ["Standard constraints"]

    def _log_action(self, phase: str, description: str):
        self.log.append({
            "phase": phase,
            "description": description,
            "iteration": self.state.iteration,
            "confidence": self.state.confidence
        })


def run_demo():
    """Run the autonomous agent demo."""
    agent = AutonomousAgent("NooSphere Agent v1")

    problems = [
        "Research and analyze the different types of intelligence in AI systems",
        "Solve the optimization problem for multi-agent coordination",
        "Build a data pipeline to process and visualize intelligence metrics",
    ]

    for i, problem in enumerate(problems, 1):
        console.print(Panel(
            f"[white]{problem}[/]",
            title=f"🎯 Mission {i}",
            border_style="magenta"
        ))

        # Execute the 4-phase cycle
        console.print("\n[bold cyan]Phase 1: PERCEPTION 👁️[/]")
        analysis = agent.perceive(problem)
        console.print(f"  Domain: [cyan]{analysis['domain']}[/]")
        console.print(f"  Complexity: [yellow]{analysis['complexity']}[/]")

        console.print("\n[bold cyan]Phase 2: REASONING 🧠[/]")
        plan = agent.reason(analysis)
        tree = Tree("📋 Execution Plan")
        for step in plan:
            tree.add(f"[white]{step}[/]")
        console.print(tree)

        console.print("\n[bold cyan]Phase 3: ACTION ⚡[/]")
        results = agent.act(plan)
        for r in results:
            console.print(f"  ✅ {r['step'][:50]}... ({r['time']:.1f}s)")

        console.print("\n[bold cyan]Phase 4: REFLECTION 🪞[/]")
        reflection = agent.reflect(results)
        console.print(f"  Success rate: [green]{reflection['success_rate']:.0%}[/]")
        console.print(f"  Total time: [yellow]{reflection['total_time']:.1f}s[/]")
        for lesson in reflection["lessons_learned"]:
            console.print(f"  📝 {lesson}")

        console.print()

    # Final agent state
    console.print(Panel.fit(
        f"[bold]Agent: {agent.name}[/]\n"
        f"Missions completed: {len(problems)}\n"
        f"Total iterations: {agent.state.iteration}\n"
        f"Final confidence: {agent.state.confidence:.2f}\n"
        f"Actions logged: {len(agent.log)}",
        title="📊 Agent Summary",
        border_style="cyan"
    ))


def main():
    """Main experiment: Autonomous AI agent demonstration."""
    console.print(Panel.fit(
        "[bold magenta]🤖 NooSphere — AI Agent Demo[/]\n"
        "[white]Experiment: Autonomous Reasoning & Execution[/]\n\n"
        "[dim]Demonstrating the Perceive → Reason → Act → Reflect[/]\n"
        "[dim]cycle of an autonomous AI agent.[/]",
        border_style="magenta"
    ))
    console.print()

    run_demo()

    console.print(Panel.fit(
        "[bold]🧠 AI Agency Assessment[/]\n\n"
        "[green]✅ Structured reasoning: Perceive → Reason → Act → Reflect[/]\n"
        "[green]✅ Plan generation and execution[/]\n"
        "[green]✅ Self-evaluation and confidence calibration[/]\n\n"
        "[yellow]⚠️ No genuine understanding of the problem[/]\n"
        "[yellow]⚠️ Plans are template-based, not truly creative[/]\n"
        "[yellow]⚠️ No real-world sensing or physical action[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

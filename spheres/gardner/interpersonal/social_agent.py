"""
🤝 NooSphere — Intelligence Interpersonnelle : Agents Sociaux
==============================================================

Cet experiment simule l'intelligence interpersonnelle via un système
multi-agents où des agents IA interagissent, négocient, et collaborent
pour atteindre des objectifs communs.

Théorie : L'intelligence interpersonnelle (Gardner) est la capacité à
comprendre les autres et à travailler efficacement avec eux. En IA,
cela se traduit par les systèmes multi-agents et la théorie des jeux.

Usage:
    python social_agent.py

Requirements:
    pip install rich
"""

import random
from dataclasses import dataclass, field
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ═══════════════════════════════════════════════════════════════
# Agent Definitions
# ═══════════════════════════════════════════════════════════════

@dataclass
class SocialAgent:
    """An agent with social attributes and interaction capabilities."""
    name: str
    personality: str  # cooperative, competitive, neutral
    empathy: float    # 0.0 to 1.0
    trust: dict = field(default_factory=dict)  # trust level toward other agents
    resources: int = 10
    score: int = 0
    interaction_log: list = field(default_factory=list)

    def get_trust(self, other_name: str) -> float:
        """Get trust level toward another agent."""
        return self.trust.get(other_name, 0.5)  # Default: neutral trust

    def update_trust(self, other_name: str, delta: float):
        """Update trust toward another agent."""
        current = self.get_trust(other_name)
        self.trust[other_name] = max(0.0, min(1.0, current + delta))

    def decide_cooperation(self, other: 'SocialAgent') -> str:
        """
        Decide whether to cooperate or defect based on personality and trust.

        Returns:
            'cooperate', 'defect', or 'negotiate'
        """
        trust_level = self.get_trust(other.name)

        if self.personality == "cooperative":
            if trust_level > 0.3:
                return "cooperate"
            elif trust_level > 0.1:
                return "negotiate"
            else:
                return "defect"

        elif self.personality == "competitive":
            if trust_level > 0.7:
                return "cooperate"
            elif trust_level > 0.4:
                return "negotiate"
            else:
                return "defect"

        else:  # neutral
            if trust_level > 0.5:
                return "cooperate"
            elif trust_level > 0.2:
                return "negotiate"
            else:
                return "defect"

    def express_emotion(self, situation: str) -> str:
        """Express an emotion based on the situation and empathy level."""
        emotions = {
            "win": ["😊 Satisfied", "🎉 Thrilled", "😌 Content"],
            "lose": ["😔 Disappointed", "😤 Frustrated", "🤔 Reflective"],
            "betrayed": ["😡 Angry", "😢 Hurt", "🧐 Suspicious"],
            "helped": ["🥰 Grateful", "😊 Appreciative", "🤝 Connected"],
        }
        options = emotions.get(situation, ["😐 Neutral"])
        # High empathy agents have more nuanced emotional responses
        if self.empathy > 0.7:
            return options[-1]  # More sophisticated response
        elif self.empathy > 0.3:
            return options[1] if len(options) > 1 else options[0]
        else:
            return options[0]


def prisoner_dilemma(agent_a: SocialAgent, agent_b: SocialAgent) -> dict:
    """
    Run a single round of the Prisoner's Dilemma between two agents.

    Payoff matrix:
        Both cooperate:  (3, 3) — mutual benefit
        A cooperates, B defects: (0, 5) — A is exploited
        A defects, B cooperates: (5, 0) — B is exploited
        Both defect: (1, 1) — mutual loss
    """
    action_a = agent_a.decide_cooperation(agent_b)
    action_b = agent_b.decide_cooperation(agent_a)

    # Resolve negotiations
    if action_a == "negotiate":
        action_a = "cooperate" if agent_b.get_trust(agent_a.name) > 0.4 else "defect"
    if action_b == "negotiate":
        action_b = "cooperate" if agent_a.get_trust(agent_b.name) > 0.4 else "defect"

    # Compute payoffs
    if action_a == "cooperate" and action_b == "cooperate":
        payoff_a, payoff_b = 3, 3
        agent_a.update_trust(agent_b.name, 0.1)
        agent_b.update_trust(agent_a.name, 0.1)
        emotion_a = agent_a.express_emotion("win")
        emotion_b = agent_b.express_emotion("win")
    elif action_a == "cooperate" and action_b == "defect":
        payoff_a, payoff_b = 0, 5
        agent_a.update_trust(agent_b.name, -0.2)
        emotion_a = agent_a.express_emotion("betrayed")
        emotion_b = agent_b.express_emotion("win")
    elif action_a == "defect" and action_b == "cooperate":
        payoff_a, payoff_b = 5, 0
        agent_b.update_trust(agent_a.name, -0.2)
        emotion_a = agent_a.express_emotion("win")
        emotion_b = agent_b.express_emotion("betrayed")
    else:
        payoff_a, payoff_b = 1, 1
        agent_a.update_trust(agent_b.name, -0.05)
        agent_b.update_trust(agent_a.name, -0.05)
        emotion_a = agent_a.express_emotion("lose")
        emotion_b = agent_b.express_emotion("lose")

    agent_a.score += payoff_a
    agent_b.score += payoff_b

    result = {
        "agent_a": agent_a.name,
        "agent_b": agent_b.name,
        "action_a": action_a,
        "action_b": action_b,
        "payoff_a": payoff_a,
        "payoff_b": payoff_b,
        "emotion_a": emotion_a,
        "emotion_b": emotion_b,
        "trust_a_to_b": agent_a.get_trust(agent_b.name),
        "trust_b_to_a": agent_b.get_trust(agent_a.name),
    }

    agent_a.interaction_log.append(result)
    agent_b.interaction_log.append(result)

    return result


def run_tournament(agents: list[SocialAgent], rounds: int = 10) -> list[dict]:
    """Run a round-robin tournament of Prisoner's Dilemma."""
    all_results = []

    for round_num in range(rounds):
        for i in range(len(agents)):
            for j in range(i + 1, len(agents)):
                result = prisoner_dilemma(agents[i], agents[j])
                result["round"] = round_num + 1
                all_results.append(result)

    return all_results


def display_tournament_results(agents: list[SocialAgent], results: list[dict]):
    """Display the tournament results."""
    # Final scores
    table = Table(title="🏆 Tournament Results", show_lines=True)
    table.add_column("Agent", style="cyan", width=15)
    table.add_column("Personality", style="white", width=14)
    table.add_column("Empathy", style="yellow", width=8)
    table.add_column("Final Score", style="bold green", width=12)
    table.add_column("Rank", justify="center", width=6)

    sorted_agents = sorted(agents, key=lambda a: a.score, reverse=True)
    for rank, agent in enumerate(sorted_agents, 1):
        medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else f"#{rank}"
        table.add_row(
            agent.name,
            agent.personality,
            f"{agent.empathy:.1f}",
            str(agent.score),
            medal
        )

    console.print(table)

    # Trust matrix
    console.print("\n[bold cyan]🤝 Final Trust Matrix[/]\n")
    trust_table = Table(show_lines=True)
    trust_table.add_column("", style="cyan", width=15)
    for agent in agents:
        trust_table.add_column(agent.name, justify="center", width=12)

    for agent in agents:
        row = []
        for other in agents:
            if agent.name == other.name:
                row.append("[dim]—[/]")
            else:
                trust = agent.get_trust(other.name)
                if trust > 0.7:
                    row.append(f"[green]{trust:.2f}[/]")
                elif trust > 0.3:
                    row.append(f"[yellow]{trust:.2f}[/]")
                else:
                    row.append(f"[red]{trust:.2f}[/]")
        trust_table.add_row(agent.name, *row)

    console.print(trust_table)


def main():
    """Main experiment: Multi-agent social interaction tournament."""
    console.print(Panel.fit(
        "[bold magenta]🤝 NooSphere — Interpersonal Intelligence[/]\n"
        "[white]Experiment: Multi-Agent Social Interaction[/]\n\n"
        "[dim]Simulating social dynamics through the Prisoner's Dilemma,[/]\n"
        "[dim]with agents that have different personalities and empathy levels.[/]",
        border_style="magenta"
    ))
    console.print()

    # Create agents with different social profiles
    agents = [
        SocialAgent(name="Alice", personality="cooperative", empathy=0.9),
        SocialAgent(name="Bob", personality="competitive", empathy=0.3),
        SocialAgent(name="Charlie", personality="neutral", empathy=0.6),
        SocialAgent(name="Diana", personality="cooperative", empathy=0.7),
        SocialAgent(name="Eve", personality="competitive", empathy=0.2),
    ]

    console.print("[bold]👥 Agents:[/]")
    for agent in agents:
        console.print(f"  • [cyan]{agent.name}[/] — {agent.personality} (empathy: {agent.empathy})")
    console.print()

    # Run tournament
    console.print("[bold cyan]🎮 Running 15-round tournament...[/]\n")
    results = run_tournament(agents, rounds=15)

    # Display results
    display_tournament_results(agents, results)

    # Analysis
    coop_agents = [a for a in agents if a.personality == "cooperative"]
    comp_agents = [a for a in agents if a.personality == "competitive"]

    avg_coop_score = sum(a.score for a in coop_agents) / len(coop_agents) if coop_agents else 0
    avg_comp_score = sum(a.score for a in comp_agents) / len(comp_agents) if comp_agents else 0

    console.print(Panel.fit(
        "[bold]🧠 Interpersonal Intelligence Assessment[/]\n\n"
        f"[white]Average cooperative agent score: [green]{avg_coop_score:.0f}[/][/]\n"
        f"[white]Average competitive agent score: [red]{avg_comp_score:.0f}[/][/]\n\n"
        "[dim]Key insight: In repeated interactions, cooperative agents[/]\n"
        "[dim]tend to build trust and achieve better long-term outcomes.[/]\n"
        "[dim]This mirrors real-world social intelligence findings.[/]\n\n"
        "[yellow]AI limitation: Agents follow rules, not genuine empathy.[/]\n"
        "[yellow]No real understanding of others' internal states.[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

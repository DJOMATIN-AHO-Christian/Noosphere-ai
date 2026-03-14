"""
🔧 NooSphere — Experiment Runner Framework
============================================

Base classes and utilities for running and reporting experiments.
All experiments can inherit from BaseExperiment for consistent structure.

Usage:
    from utils.experiment_runner import BaseExperiment

    class MyExperiment(BaseExperiment):
        def setup(self): ...
        def run(self): ...
        def evaluate(self): ...
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class ExperimentResult:
    """Standard result format for all experiments."""
    experiment_name: str
    sphere: str
    timestamp: str = ""
    duration_seconds: float = 0.0
    metrics: dict = field(default_factory=dict)
    raw_data: list = field(default_factory=list)
    summary: str = ""
    score: float = 0.0

    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.now().isoformat()


class BaseExperiment(ABC):
    """
    Base class for all NooSphere experiments.

    Provides a standard lifecycle:
    1. setup() — Initialize resources
    2. run() — Execute the experiment
    3. evaluate() — Assess results
    4. report() — Generate a formatted report
    """

    def __init__(self, name: str, sphere: str):
        self.name = name
        self.sphere = sphere
        self.result = ExperimentResult(experiment_name=name, sphere=sphere)
        self._start_time = None

    @abstractmethod
    def setup(self) -> None:
        """Initialize resources needed for the experiment."""
        pass

    @abstractmethod
    def run(self) -> Any:
        """Execute the main experiment logic."""
        pass

    @abstractmethod
    def evaluate(self, run_output: Any) -> dict:
        """Evaluate the results and return metrics."""
        pass

    def report(self) -> str:
        """Generate a formatted report of the experiment."""
        lines = [
            f"═══ {self.name} ═══",
            f"Sphere: {self.sphere}",
            f"Time: {self.result.timestamp}",
            f"Duration: {self.result.duration_seconds:.2f}s",
            f"Score: {self.result.score:.2f}",
            "",
            "Metrics:",
        ]
        for key, value in self.result.metrics.items():
            lines.append(f"  {key}: {value}")

        if self.result.summary:
            lines.extend(["", "Summary:", self.result.summary])

        return "\n".join(lines)

    def execute(self) -> ExperimentResult:
        """
        Run the full experiment lifecycle.

        Returns:
            ExperimentResult with all metrics and data
        """
        import time

        # Setup
        self.setup()

        # Run
        self._start_time = time.time()
        run_output = self.run()
        self.result.duration_seconds = time.time() - self._start_time

        # Evaluate
        metrics = self.evaluate(run_output)
        self.result.metrics = metrics

        return self.result

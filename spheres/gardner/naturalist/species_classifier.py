"""
🌿 NooSphere — Intelligence Naturaliste : Classification d'Espèces
====================================================================

Cet experiment simule l'intelligence naturaliste en construisant un
classificateur qui identifie des espèces basé sur leurs caractéristiques
(utilise le dataset Iris de scikit-learn comme démonstration).

Théorie : L'intelligence naturaliste (Gardner) est la capacité à
reconnaître et classer les éléments du monde naturel. La classification
automatique (ML) en est l'analogue IA direct.

Usage:
    python species_classifier.py

Requirements:
    pip install scikit-learn numpy matplotlib rich
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def load_iris_dataset():
    """Load the classic Iris flower dataset."""
    try:
        from sklearn.datasets import load_iris
        data = load_iris()
        return data
    except ImportError:
        console.print("[bold red]❌ scikit-learn not installed.[/]")
        console.print("Run: pip install scikit-learn")
        sys.exit(1)


def train_classifier(X_train, y_train):
    """Train multiple classifiers and return them."""
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.svm import SVC

    classifiers = {
        "🌳 Decision Tree": DecisionTreeClassifier(random_state=42),
        "🌲 Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
        "📍 K-Nearest Neighbors": KNeighborsClassifier(n_neighbors=3),
        "🎯 SVM": SVC(kernel="rbf", random_state=42),
    }

    trained = {}
    for name, clf in classifiers.items():
        clf.fit(X_train, y_train)
        trained[name] = clf

    return trained


def evaluate_classifiers(classifiers: dict, X_test, y_test, target_names) -> list[dict]:
    """Evaluate all classifiers and return results."""
    from sklearn.metrics import accuracy_score, classification_report
    import numpy as np

    results = []
    for name, clf in classifiers.items():
        predictions = clf.predict(X_test)
        accuracy = accuracy_score(y_test, predictions)

        # Per-class accuracy
        class_accuracies = {}
        for i, class_name in enumerate(target_names):
            mask = y_test == i
            if mask.sum() > 0:
                class_acc = (predictions[mask] == y_test[mask]).mean()
                class_accuracies[class_name] = class_acc

        results.append({
            "name": name,
            "accuracy": accuracy,
            "class_accuracies": class_accuracies,
            "predictions": predictions
        })

    return results


def display_results(results: list[dict], target_names: list[str]):
    """Display classification results."""
    # Overall comparison
    table = Table(title="🌿 Species Classification Results", show_lines=True)
    table.add_column("Classifier", style="cyan", width=25)
    table.add_column("Overall Accuracy", style="bold green", width=18)
    for name in target_names:
        table.add_column(name, justify="center", width=14)

    for result in sorted(results, key=lambda r: r["accuracy"], reverse=True):
        row = [result["name"], f"{result['accuracy']:.2%}"]
        for class_name in target_names:
            acc = result["class_accuracies"].get(class_name, 0)
            color = "green" if acc > 0.9 else "yellow" if acc > 0.7 else "red"
            row.append(f"[{color}]{acc:.2%}[/{color}]")
        table.add_row(*row)

    console.print(table)


def analyze_features(data):
    """Analyze which features are most important for classification."""
    import numpy as np

    console.print("\n[bold cyan]🔍 Feature Analysis[/]\n")

    feature_names = data.feature_names
    target_names = data.target_names

    table = Table(title="📏 Feature Statistics by Species", show_lines=True)
    table.add_column("Feature", style="cyan", width=22)
    for name in target_names:
        table.add_column(name, justify="center", width=16)

    for i, feature in enumerate(feature_names):
        row = [feature]
        for j in range(len(target_names)):
            mask = data.target == j
            values = data.data[mask, i]
            row.append(f"{np.mean(values):.2f} ± {np.std(values):.2f}")
        table.add_row(*row)

    console.print(table)


def save_visualization(data, classifiers):
    """Generate and save classification visualization."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np

        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        fig.suptitle("NooSphere — Naturalist Intelligence: Species Classification",
                     fontsize=14, fontweight="bold")

        colors = ["#FF6B6B", "#4ECDC4", "#6C5CE7"]
        target_names = list(data.target_names)

        # Plot 1: Feature scatter (sepal length vs width)
        ax1 = axes[0]
        for i, name in enumerate(target_names):
            mask = data.target == i
            ax1.scatter(data.data[mask, 0], data.data[mask, 1],
                       c=colors[i], label=name, alpha=0.7, s=60)
        ax1.set_xlabel("Sepal Length (cm)")
        ax1.set_ylabel("Sepal Width (cm)")
        ax1.set_title("Sepal Dimensions")
        ax1.legend()
        ax1.grid(True, alpha=0.3)

        # Plot 2: Feature scatter (petal length vs width)
        ax2 = axes[1]
        for i, name in enumerate(target_names):
            mask = data.target == i
            ax2.scatter(data.data[mask, 2], data.data[mask, 3],
                       c=colors[i], label=name, alpha=0.7, s=60)
        ax2.set_xlabel("Petal Length (cm)")
        ax2.set_ylabel("Petal Width (cm)")
        ax2.set_title("Petal Dimensions")
        ax2.legend()
        ax2.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig("species_classification_output.png", dpi=150, bbox_inches="tight")
        console.print("\n[green]📸 Saved visualization to species_classification_output.png[/]")

    except ImportError:
        console.print("[yellow]⚠️ matplotlib not available — skipping visualization[/]")


def main():
    """Main experiment: Species classification with multiple algorithms."""
    console.print(Panel.fit(
        "[bold magenta]🌿 NooSphere — Naturalist Intelligence[/]\n"
        "[white]Experiment: Species Classification (Iris Dataset)[/]\n\n"
        "[dim]Testing the AI's ability to classify natural species[/]\n"
        "[dim]based on physical characteristics — the core of[/]\n"
        "[dim]naturalist intelligence.[/]",
        border_style="magenta"
    ))
    console.print()

    # Load data
    data = load_iris_dataset()
    target_names = list(data.target_names)

    console.print(f"[bold]📊 Dataset: {len(data.data)} samples, {len(data.feature_names)} features[/]")
    console.print(f"[bold]🌸 Species: {', '.join(target_names)}[/]\n")

    # Split data
    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.3, random_state=42
    )

    # Train and evaluate
    classifiers = train_classifier(X_train, y_train)
    results = evaluate_classifiers(classifiers, X_test, y_test, target_names)

    # Display
    display_results(results, target_names)
    analyze_features(data)
    save_visualization(data, classifiers)

    # Best classifier
    best = max(results, key=lambda r: r["accuracy"])

    console.print(Panel.fit(
        f"[bold]🧠 Naturalist Intelligence Assessment[/]\n\n"
        f"[white]Best classifier: {best['name']} ({best['accuracy']:.2%} accuracy)[/]\n\n"
        f"[green]✅ Pattern recognition in natural features[/]\n"
        f"[green]✅ Multi-species classification[/]\n"
        f"[green]✅ Feature importance analysis[/]\n\n"
        f"[yellow]⚠️ AI works on quantified features, not holistic perception[/]\n"
        f"[yellow]⚠️ Cannot 'experience' nature or appreciate biodiversity[/]\n"
        f"[yellow]⚠️ Requires labeled data — humans classify from intuition[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

"""
👁️ NooSphere — Intelligence Spatiale : Reconnaissance d'Images
===============================================================

Cet experiment explore l'intelligence spatiale/visuelle de l'IA en
utilisant un modèle pré-entraîné pour classifier des images.

Théorie : L'intelligence spatiale (Gardner) est la capacité à percevoir
le monde visuel avec précision et à manipuler des représentations mentales.
La Computer Vision en est l'analogue IA.

Usage:
    python image_recognition.py

Requirements:
    pip install torch torchvision Pillow rich requests
"""

import sys
import io
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def load_model():
    """Load a pre-trained image classification model."""
    try:
        import torch
        import torchvision.models as models
        import torchvision.transforms as transforms

        console.print("[bold cyan]⏳ Loading ResNet-50 model...[/]")
        model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
        model.eval()

        # Standard ImageNet preprocessing
        preprocess = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            ),
        ])

        console.print("[bold green]✅ Model loaded![/]\n")
        return model, preprocess
    except ImportError as e:
        console.print(f"[bold red]❌ Missing dependency: {e}[/]")
        console.print("Run: pip install torch torchvision Pillow")
        sys.exit(1)


def load_imagenet_labels() -> list[str]:
    """Load ImageNet class labels."""
    try:
        import requests
        url = "https://raw.githubusercontent.com/pytorch/hub/master/imagenet_classes.txt"
        response = requests.get(url, timeout=10)
        return [line.strip() for line in response.text.splitlines()]
    except Exception:
        # Fallback: return numbered labels
        return [f"class_{i}" for i in range(1000)]


def classify_from_url(model, preprocess, url: str, labels: list[str]) -> list[dict]:
    """Classify an image from a URL."""
    import torch
    import requests
    from PIL import Image

    try:
        response = requests.get(url, timeout=15)
        image = Image.open(io.BytesIO(response.content)).convert("RGB")

        input_tensor = preprocess(image).unsqueeze(0)

        with torch.no_grad():
            output = model(input_tensor)

        probabilities = torch.nn.functional.softmax(output[0], dim=0)
        top5_prob, top5_idx = torch.topk(probabilities, 5)

        results = []
        for prob, idx in zip(top5_prob, top5_idx):
            results.append({
                "label": labels[idx.item()] if idx.item() < len(labels) else f"class_{idx.item()}",
                "probability": prob.item()
            })
        return results
    except Exception as e:
        console.print(f"[red]Error processing image: {e}[/]")
        return []


def run_classification_demo(model, preprocess, labels: list[str]):
    """Run classification on sample images."""
    # Test images from public URLs
    test_images = [
        {
            "name": "Golden Retriever",
            "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/bd/Golden_Retriever_Dukedestiny01_dbread08.jpg/800px-Golden_Retriever_Dukedestiny01_dread08.jpg",
            "expected": "golden retriever"
        },
        {
            "name": "Tabby Cat",
            "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Cat_November_2010-1a.jpg/800px-Cat_November_2010-1a.jpg",
            "expected": "tabby"
        },
        {
            "name": "Sunflower",
            "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/40/Sunflower_from_Silesia2.jpg/800px-Sunflower_from_Silesia2.jpg",
            "expected": "sunflower"
        },
    ]

    table = Table(
        title="👁️ Image Classification Results",
        show_lines=True,
        title_style="bold magenta"
    )
    table.add_column("Image", style="cyan", width=20)
    table.add_column("Top Prediction", style="bold white", width=25)
    table.add_column("Confidence", style="green", width=12)
    table.add_column("Expected", style="dim", width=20)
    table.add_column("Match", justify="center", width=6)

    correct = 0
    total = len(test_images)

    for img_info in test_images:
        console.print(f"[cyan]🔄 Classifying: {img_info['name']}...[/]")
        results = classify_from_url(model, preprocess, img_info["url"], labels)

        if results:
            top = results[0]
            is_match = img_info["expected"].lower() in top["label"].lower()
            if is_match:
                correct += 1

            table.add_row(
                img_info["name"],
                top["label"],
                f"{top['probability']:.2%}",
                img_info["expected"],
                "[green]✅[/]" if is_match else "[red]❌[/]"
            )

            # Show top 5 for detail
            top5_str = ", ".join(
                "{} ({:.1%})".format(r["label"], r["probability"]) for r in results
            )
            console.print(f"  Top 5: {top5_str}")
        else:
            table.add_row(
                img_info["name"],
                "Error",
                "N/A",
                img_info["expected"],
                "[yellow]⚠️[/]"
            )

    console.print()
    console.print(table)

    score = (correct / total) * 100 if total > 0 else 0
    console.print(Panel.fit(
        f"[bold]🧠 Spatial Intelligence Score: [cyan]{score:.0f}%[/] ({correct}/{total})[/]\n\n"
        f"[dim]ResNet-50 pre-trained on ImageNet (1000 classes)[/]\n"
        f"[dim]Tests image recognition — a core spatial intelligence capability.[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


def main():
    """Main experiment: Image classification with pre-trained CNN."""
    console.print(Panel.fit(
        "[bold magenta]👁️ NooSphere — Spatial Intelligence[/]\n"
        "[white]Experiment: Image Recognition with Deep Learning[/]\n\n"
        "[dim]Testing the AI's ability to perceive and classify[/]\n"
        "[dim]visual content — the core of spatial intelligence.[/]",
        border_style="magenta"
    ))
    console.print()

    model, preprocess = load_model()
    labels = load_imagenet_labels()
    run_classification_demo(model, preprocess, labels)


if __name__ == "__main__":
    main()

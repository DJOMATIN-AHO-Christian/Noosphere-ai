# 🤝 Contributing to NooSphere

Thank you for your interest in contributing to NooSphere! This research project thrives on collaboration.

## 📋 How to Contribute

### 1. Adding a New Experiment

Each experiment should follow this structure:

```
spheres/<sphere-name>/<sub-intelligence>/
├── README.md           # Theory + how to run
└── experiment_name.py  # Self-contained, documented experiment
```

**Experiment conventions:**
- Use Python 3.10+
- Include docstrings explaining the scientific basis
- Use the shared `utils/experiment_runner.py` framework when possible
- Print clear, readable output
- Handle missing API keys gracefully (use environment variables)

### 2. Improving Documentation

- Fix typos, clarify explanations
- Add references to academic papers
- Translate content (French/English)

### 3. Proposing a New Intelligence Sphere

Open an issue with:
- The theory or model you'd like to explore
- Suggested experiment ideas
- References to key research papers

## 🔧 Development Setup

```bash
git clone https://github.com/YOUR_USERNAME/noosphere-ai.git
cd noosphere-ai
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 📐 Code Style

- **PEP 8** compliant
- Maximum line length: **120 characters**
- Use type hints where applicable
- Document all functions with docstrings

## 🔄 Pull Request Process

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/my-experiment`
3. Write clear commit messages
4. Ensure all scripts run without errors
5. Open a PR with a description of your changes

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.

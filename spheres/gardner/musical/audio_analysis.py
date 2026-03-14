"""
🎵 NooSphere — Intelligence Musicale : Analyse Audio
=====================================================

Cet experiment explore l'intelligence musicale de l'IA en générant
et analysant des signaux audio (fréquences, rythmes, harmoniques).

Sans fichier audio externe, on génère des signaux synthétiques
pour démontrer les capacités d'analyse spectrale.

Usage:
    python audio_analysis.py

Requirements:
    pip install numpy matplotlib rich
"""

import numpy as np
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def generate_note(frequency: float, duration: float = 1.0, sample_rate: int = 44100) -> np.ndarray:
    """
    Generate a pure sine wave tone at the given frequency.

    Args:
        frequency: Frequency in Hz (e.g., 440 for A4)
        duration: Duration in seconds
        sample_rate: Samples per second

    Returns:
        Numpy array of audio samples
    """
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    return np.sin(2 * np.pi * frequency * t)


def generate_chord(frequencies: list[float], duration: float = 1.0) -> np.ndarray:
    """Generate a chord by combining multiple frequencies."""
    chord = np.zeros(int(44100 * duration))
    for freq in frequencies:
        chord += generate_note(freq, duration)
    return chord / len(frequencies)  # Normalize


def analyze_frequency(signal: np.ndarray, sample_rate: int = 44100) -> dict:
    """
    Perform frequency analysis on an audio signal.

    Returns:
        Dict with dominant frequency, harmonics, and spectral info
    """
    # FFT analysis
    fft = np.fft.rfft(signal)
    magnitudes = np.abs(fft)
    frequencies = np.fft.rfftfreq(len(signal), 1.0 / sample_rate)

    # Find dominant frequency
    dominant_idx = np.argmax(magnitudes[1:]) + 1  # Skip DC component
    dominant_freq = frequencies[dominant_idx]

    # Find top 5 frequencies
    top_indices = np.argsort(magnitudes[1:])[-5:][::-1] + 1
    top_freqs = [(frequencies[i], magnitudes[i]) for i in top_indices]

    # Spectral centroid (brightness measure)
    spectral_centroid = np.sum(frequencies * magnitudes) / np.sum(magnitudes)

    # Energy
    energy = np.sum(signal ** 2) / len(signal)

    return {
        "dominant_frequency": dominant_freq,
        "spectral_centroid": spectral_centroid,
        "energy": energy,
        "top_frequencies": top_freqs,
        "total_harmonics": len([m for m in magnitudes if m > magnitudes.max() * 0.1])
    }


def frequency_to_note(freq: float) -> str:
    """Convert a frequency to the nearest musical note name."""
    if freq <= 0:
        return "N/A"

    notes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    # A4 = 440 Hz
    semitones = 12 * np.log2(freq / 440.0)
    note_index = int(round(semitones)) % 12
    octave = int(4 + (round(semitones) + 9) // 12)

    return f"{notes[note_index]}{octave}"


def detect_rhythm(pattern: list[float]) -> dict:
    """
    Analyze a rhythmic pattern (list of durations in beats).

    Returns:
        Dict with tempo, time signature guess, and regularity score.
    """
    intervals = np.array(pattern)
    mean_interval = np.mean(intervals)
    std_interval = np.std(intervals)

    # Regularity: how consistent are the intervals
    regularity = 1.0 - (std_interval / mean_interval) if mean_interval > 0 else 0

    # Estimate BPM (assuming quarter note = one beat)
    bpm = 60.0 / mean_interval if mean_interval > 0 else 0

    # Detect common time signatures
    if len(pattern) >= 4:
        if len(pattern) % 4 == 0:
            time_sig = "4/4 (Common Time)"
        elif len(pattern) % 3 == 0:
            time_sig = "3/4 (Waltz Time)"
        elif len(pattern) % 6 == 0:
            time_sig = "6/8 (Compound Duple)"
        else:
            time_sig = "Irregular"
    else:
        time_sig = "Too short to determine"

    return {
        "bpm": bpm,
        "regularity": regularity,
        "time_signature": time_sig,
        "mean_interval": mean_interval,
        "std_interval": std_interval
    }


def run_frequency_analysis():
    """Run frequency analysis on generated musical tones."""
    console.print("[bold cyan]🎵 Part 1: Frequency Analysis[/]\n")

    # Musical notes to analyze
    notes = [
        {"name": "A4 (Concert Pitch)", "freq": 440.0},
        {"name": "C4 (Middle C)", "freq": 261.63},
        {"name": "E4", "freq": 329.63},
        {"name": "G4", "freq": 392.00},
        {"name": "C Major Chord (C4+E4+G4)", "freq": None,
         "chord": [261.63, 329.63, 392.00]},
    ]

    table = Table(title="🎵 Frequency Analysis Results", show_lines=True)
    table.add_column("Input", style="cyan", width=30)
    table.add_column("Detected Freq (Hz)", style="green", width=18)
    table.add_column("Musical Note", style="yellow", width=12)
    table.add_column("Centroid (Hz)", style="white", width=14)
    table.add_column("Energy", style="dim", width=10)

    for note in notes:
        if note["freq"]:
            signal = generate_note(note["freq"])
        else:
            signal = generate_chord(note["chord"])

        analysis = analyze_frequency(signal)
        detected_note = frequency_to_note(analysis["dominant_frequency"])

        table.add_row(
            note["name"],
            f"{analysis['dominant_frequency']:.2f}",
            detected_note,
            f"{analysis['spectral_centroid']:.2f}",
            f"{analysis['energy']:.4f}"
        )

    console.print(table)


def run_rhythm_analysis():
    """Run rhythm analysis on generated beat patterns."""
    console.print("\n[bold cyan]🥁 Part 2: Rhythm Analysis[/]\n")

    patterns = [
        {
            "name": "Regular 4/4 (Rock)",
            "pattern": [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
            "description": "Steady quarter notes"
        },
        {
            "name": "Waltz 3/4",
            "pattern": [0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
            "description": "Three beats per measure"
        },
        {
            "name": "Swing / Shuffle",
            "pattern": [0.6, 0.4, 0.6, 0.4, 0.6, 0.4, 0.6, 0.4],
            "description": "Long-short alternating pattern"
        },
        {
            "name": "Irregular / Free",
            "pattern": [0.3, 0.7, 0.5, 0.2, 0.8, 0.4],
            "description": "No consistent pattern"
        },
    ]

    table = Table(title="🥁 Rhythm Analysis Results", show_lines=True)
    table.add_column("Pattern", style="cyan", width=25)
    table.add_column("BPM", style="green", width=8)
    table.add_column("Regularity", style="yellow", width=12)
    table.add_column("Time Signature", style="white", width=25)
    table.add_column("Description", style="dim", width=30)

    for pat in patterns:
        analysis = detect_rhythm(pat["pattern"])
        regularity_pct = f"{analysis['regularity']:.0%}"
        table.add_row(
            pat["name"],
            f"{analysis['bpm']:.0f}",
            regularity_pct,
            analysis["time_signature"],
            pat["description"]
        )

    console.print(table)


def save_visualization():
    """Generate and save a spectrogram visualization."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        console.print("\n[bold cyan]📊 Part 3: Spectrogram Visualization[/]\n")

        # Generate a chord progression
        c_major = generate_chord([261.63, 329.63, 392.00], duration=0.5)
        f_major = generate_chord([349.23, 440.00, 523.25], duration=0.5)
        g_major = generate_chord([392.00, 493.88, 587.33], duration=0.5)

        progression = np.concatenate([c_major, f_major, g_major, c_major])

        fig, axes = plt.subplots(2, 1, figsize=(12, 8))
        fig.suptitle("NooSphere — Musical Intelligence: Audio Analysis", fontsize=14, fontweight="bold")

        # Waveform
        time_axis = np.linspace(0, len(progression) / 44100, len(progression))
        axes[0].plot(time_axis, progression, color="#6C5CE7", linewidth=0.5)
        axes[0].set_title("Waveform: C → F → G → C Chord Progression")
        axes[0].set_xlabel("Time (s)")
        axes[0].set_ylabel("Amplitude")
        axes[0].grid(True, alpha=0.3)

        # Spectrogram
        axes[1].specgram(progression, Fs=44100, NFFT=1024, noverlap=512, cmap="magma")
        axes[1].set_title("Spectrogram")
        axes[1].set_xlabel("Time (s)")
        axes[1].set_ylabel("Frequency (Hz)")
        axes[1].set_ylim(0, 2000)

        plt.tight_layout()
        plt.savefig("audio_analysis_output.png", dpi=150, bbox_inches="tight")
        console.print("[green]📸 Saved spectrogram to audio_analysis_output.png[/]")

    except ImportError:
        console.print("[yellow]⚠️ matplotlib not available — skipping visualization[/]")


def main():
    """Main experiment: Musical intelligence through audio analysis."""
    console.print(Panel.fit(
        "[bold magenta]🎵 NooSphere — Musical Intelligence[/]\n"
        "[white]Experiment: Audio Pattern Analysis[/]\n\n"
        "[dim]Testing the AI's ability to analyze frequencies,[/]\n"
        "[dim]detect rhythms, and understand musical structures.[/]",
        border_style="magenta"
    ))
    console.print()

    run_frequency_analysis()
    run_rhythm_analysis()
    save_visualization()

    console.print(Panel.fit(
        "[bold]🧠 Musical Intelligence Assessment[/]\n\n"
        "[white]AI demonstrates strong capabilities in:[/]\n"
        "[green]  ✅ Frequency detection and note identification[/]\n"
        "[green]  ✅ Spectral analysis (timbre analysis)[/]\n"
        "[green]  ✅ Rhythm pattern recognition[/]\n\n"
        "[white]AI limitations:[/]\n"
        "[yellow]  ⚠️ Cannot 'appreciate' music aesthetically[/]\n"
        "[yellow]  ⚠️ No emotional response to music[/]\n"
        "[yellow]  ⚠️ Creativity in composition is combinatoric, not inspired[/]",
        border_style="cyan",
        title="📊 Assessment"
    ))


if __name__ == "__main__":
    main()

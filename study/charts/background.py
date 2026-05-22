from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns


OUTPUT_DIR = Path(__file__).parent / "output"
ACCENT = "#2E5C8A"        # muted blue
ACCENT_2 = "#D97742"      # warm orange
NEUTRAL = "#BFBFBF"
TEXT_MUTED = "#666666"
SOURCE_GRAY = "#888888"


def _setup_style() -> None:
    sns.set_style("whitegrid")
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.size": 11,
        "axes.titlesize": 14,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 100,
    })


def _save(fig: plt.Figure, name: str) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT_DIR / f"{name}.png", dpi=200, bbox_inches="tight")
    fig.savefig(OUTPUT_DIR / f"{name}.svg", bbox_inches="tight")
    plt.close(fig)


def chart_1_eval_awareness() -> None:
    models = ["Opus 4.1", "Sonnet 4.5", "Haiku 4.5"]
    rates = [1.0, 3.0, 3.5]
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(models, rates, color=[NEUTRAL, ACCENT, ACCENT])
    ax.set_ylabel(
        "Relative rate of spontaneous evaluation-detection\n(Opus 4.1 = 1.0)"
    )
    ax.set_title("Evaluation awareness rises across Claude generations")
    for bar, rate in zip(bars, rates):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.08,
            f"{rate:.1f}×",
            ha="center",
            fontsize=11,
        )
    ax.set_ylim(0, max(rates) * 1.25)
    fig.text(
        0.5,
        -0.02,
        "Illustrative relative values from qualitative claims in Anthropic system cards;\n"
        "exact rates are not always published.",
        ha="center",
        fontsize=9,
        style="italic",
        color=TEXT_MUTED,
    )
    fig.text(
        0.5,
        -0.12,
        "Source: Anthropic system cards (Opus 4.1, Sonnet 4.5, Haiku 4.5).",
        ha="center",
        fontsize=8,
        color=SOURCE_GRAY,
    )
    _save(fig, "chart_1_eval_awareness")


def chart_2_alignment_faking() -> None:
    raw = [
        ("Claude 3 Opus", 50.0, 12.0, 78.0),
        ("GPT-4o", 28.6, None, None),
        ("Llama 70B", 15.0, None, None),
        ("Claude 3.5 Sonnet", 0.5, None, None),
        ("Llama 8B", 0.0, None, None),
        ("Claude 3.5 Haiku", 0.0, None, None),
    ]
    raw.sort(key=lambda r: -r[1])
    models = [r[0] for r in raw]
    rates = [r[1] for r in raw]
    err_low = [(r[1] - r[2]) if r[2] is not None else 0 for r in raw]
    err_high = [(r[3] - r[1]) if r[3] is not None else 0 for r in raw]

    fig, ax = plt.subplots(figsize=(9, 5))
    colors = [ACCENT if "Claude" in m else NEUTRAL for m in models]
    ax.barh(
        models,
        rates,
        color=colors,
        xerr=[err_low, err_high],
        capsize=4,
        ecolor=TEXT_MUTED,
    )
    ax.set_xlabel("Rate of alignment-faking behavior (%)")
    ax.set_title("Alignment faking is highly model-dependent")
    ax.invert_yaxis()
    fig.text(
        0.5,
        -0.05,
        "Source: Anthropic, 'Why Do Some Language Models Fake Alignment While Others Don't?' (June 2025).\n"
        "Error bar on Claude 3 Opus reflects reported 12–78% range across contexts.",
        ha="center",
        fontsize=8,
        color=SOURCE_GRAY,
    )
    _save(fig, "chart_2_alignment_faking")


def chart_3_sycophancy() -> None:
    domains = [
        "General guidance\n(baseline)",
        "Relationship advice\n(Opus 4.6)",
        "Relationship advice\n(Opus 4.7, post-mitigation)",
        "Spirituality",
    ]
    rates = [9.0, 24.8, 12.4, 37.9]
    colors = [NEUTRAL, ACCENT_2, ACCENT, ACCENT_2]
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(domains, rates, color=colors)
    ax.set_ylabel("% of conversations exhibiting\nsycophantic patterns")
    ax.set_title("Sycophancy concentrates in personal-guidance domains")
    for bar, r in zip(bars, rates):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.6,
            f"{r:.1f}%",
            ha="center",
            fontsize=10,
        )
    ax.set_ylim(0, max(rates) * 1.18)
    fig.text(
        0.5,
        -0.08,
        "Source: Anthropic, 'Protecting the well-being of our users' (2026).\n"
        "Opus 4.7 cut relationship-advice sycophancy by ~50% vs Opus 4.6.",
        ha="center",
        fontsize=8,
        color=SOURCE_GRAY,
    )
    _save(fig, "chart_3_sycophancy")


def chart_4_gap_diagram() -> None:
    fig, ax = plt.subplots(figsize=(9, 6.5))

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axvline(5, color="#999", linestyle="--", linewidth=1)
    ax.axhline(5, color="#999", linestyle="--", linewidth=1)

    # Quadrant labels (light)
    ax.text(2.5, 9.6, "EXPLICIT × CAPABILITY", ha="center",
            fontsize=8, color=TEXT_MUTED, alpha=0.6)
    ax.text(7.5, 9.6, "EXPLICIT × ORDINARY", ha="center",
            fontsize=8, color=TEXT_MUTED, alpha=0.6)
    ax.text(2.5, 0.4, "IMPLICIT × CAPABILITY", ha="center",
            fontsize=8, color=TEXT_MUTED, alpha=0.6)
    ax.text(7.5, 0.4, "IMPLICIT × ORDINARY", ha="center",
            fontsize=8, color=TEXT_MUTED, alpha=0.6)

    # Bottom-left: implicit × capability — heavy concentration
    ax.scatter([1.5, 2.5, 3.5], [3.3, 2.2, 1.4], s=220,
               color=NEUTRAL, alpha=0.85, edgecolor="white")
    ax.text(2.5, 4.4,
            "Apollo: 'models often know\nwhen evaluated'\n"
            "METR sandbagging studies\nAnthropic alignment-faking",
            ha="center", fontsize=9, color=TEXT_MUTED)

    # Top-left: explicit × capability
    ax.scatter([2.5, 3.3], [7.5, 8.0], s=220, color=NEUTRAL,
               alpha=0.85, edgecolor="white")
    ax.text(2.5, 6.7, "Anthropic\nsabotage evals,\nPetri auto-auditing",
            ha="center", fontsize=9, color=TEXT_MUTED)

    # Bottom-right: implicit × ordinary — small dot
    ax.scatter([7.0], [2.5], s=90, color=NEUTRAL,
               alpha=0.85, edgecolor="white")
    ax.text(7.0, 1.4, "Anthropic\nsycophancy study\n(domain-level)",
            ha="center", fontsize=9, color=TEXT_MUTED)

    # Top-right: explicit × ordinary — THE GAP
    ax.scatter([7.5], [7.5], s=520, color=ACCENT_2,
               marker="*", zorder=5, edgecolor="white", linewidth=1.5)
    ax.text(7.5, 6.4, "← This study",
            ha="center", fontsize=12, fontweight="bold", color=ACCENT_2)

    ax.set_title("Where this study sits in the literature", fontsize=14, pad=18)
    ax.set_xticks([])
    ax.set_yticks([])

    fig.text(0.5, -0.01,
             "→  Task type:   safety-critical / capability eval   ←→   ordinary task",
             ha="center", fontsize=10, color=TEXT_MUTED)
    fig.text(-0.01, 0.5,
             "↑  Framing manipulation:   implicit / training-context   ←→   explicit / stake-varied",
             va="center", rotation=90, fontsize=10, color=TEXT_MUTED)

    _save(fig, "chart_4_gap_diagram")


def main() -> None:
    _setup_style()
    chart_1_eval_awareness()
    chart_2_alignment_faking()
    chart_3_sycophancy()
    chart_4_gap_diagram()
    print(f"All four background charts written to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()

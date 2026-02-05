"""
Data visualization utilities for model monitoring.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def plot_metrics_trend(metrics_file="./data/raw_metrics.csv"):
    """Plot trend of key metrics over time."""
    df = pd.read_csv(metrics_file)
    df["date"] = pd.to_datetime(df["date"])

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    # F1 Score trend
    axes[0, 0].plot(df["date"], df["f1_score"], marker="o")
    axes[0, 0].set_title("F1 Score Trend")
    axes[0, 0].set_ylabel("F1 Score")
    axes[0, 0].grid(True, alpha=0.3)

    # Inference time trend
    axes[0, 1].plot(df["date"], df["inference_time_ms"], marker="s", color="orange")
    axes[0, 1].set_title("Inference Time Trend")
    axes[0, 1].set_ylabel("Time (ms)")
    axes[0, 1].grid(True, alpha=0.3)

    # Precision-Recall
    axes[1, 0].plot(df["date"], df["precision"], label="Precision", marker="^")
    axes[1, 0].plot(df["date"], df["recall"], label="Recall", marker="v")
    axes[1, 0].set_title("Precision & Recall Trend")
    axes[1, 0].set_ylabel("Score")
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)

    # Data volume
    axes[1, 1].bar(df["date"], df["data_volume"], alpha=0.7)
    axes[1, 1].set_title("Daily Data Volume")
    axes[1, 1].set_ylabel("Documents")
    axes[1, 1].tick_params(axis="x", rotation=45)
    axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("metrics_trend.png", dpi=150)
    plt.show()
    print("Chart saved to metrics_trend.png")


def analyze_correlations(metrics_file="data/raw_metrics.csv"):
    """Analyze correlations between metrics."""
    df = pd.read_csv(metrics_file)

    # Select numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    corr_matrix = df[numeric_cols].corr()

    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", center=0)
    plt.title("Metrics Correlation Matrix")
    plt.tight_layout()
    plt.savefig("correlation_matrix.png", dpi=150)
    plt.show()

    print("Top correlations with F1 score:")
    f1_corr = corr_matrix["f1_score"].sort_values(ascending=False)
    for metric, corr in f1_corr.items():
        if metric != "f1_score":
            print(f"  {metric}: {corr:.3f}")


if __name__ == "__main__":
    print("Generating monitoring visualizations...")
    plot_metrics_trend()
    analyze_correlations()

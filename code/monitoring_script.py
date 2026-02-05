import pandas as pd


class ModelMonitor:
    def __init__(self, metrics_file="data/raw_metrics.csv"):
        self.metrics = pd.read_csv(metrics_file)
        self.thresholds = {
            "f1_score": 0.90,
            "inference_time_ms": 100,
            "precision": 0.88,
            "recall": 0.87,
        }

    def check_anomalies(self):
        """Détecte les anomalies dans les métriques"""
        recent = self.metrics.tail(7)
        anomalies = []

        for metric, threshold in self.thresholds.items():
            if metric in recent.columns:
                avg_value = recent[metric].mean()
                if avg_value < threshold:
                    anomalies.append(
                        {
                            "metric": metric,
                            "value": avg_value,
                            "threshold": threshold,
                            "severity": "HIGH"
                            if avg_value < threshold * 0.9
                            else "MEDIUM",
                        }
                    )

        return anomalies

    def analyze_trend(self):
        """Analyse la tendance des performances"""
        before = self.metrics[self.metrics["date"] < "2024-03-20"]
        after = self.metrics[self.metrics["date"] >= "2024-03-20"]

        if len(before) == 0 or len(after) == 0:
            return {}

        analysis = {}
        metrics_to_check = ["f1_score", "precision", "recall", "inference_time_ms"]

        for metric in metrics_to_check:
            if metric in before.columns and metric in after.columns:
                before_avg = before[metric].mean()
                after_avg = after[metric].mean()
                change_pct = (after_avg - before_avg) / before_avg * 100

                analysis[metric] = {
                    "before": before_avg,
                    "after": after_avg,
                    "change_pct": change_pct,
                    "significant": abs(change_pct) > 10,
                }

        return analysis


# Exemple d'utilisation
if __name__ == "__main__":
    monitor = ModelMonitor()

    print("=== Dernières anomalies détectées ===")
    anomalies = monitor.check_anomalies()
    for anomaly in anomalies:
        print(
            f"{anomaly['metric']}: {anomaly['value']:.3f} (seuil: {anomaly['threshold']})"
        )

    print("\n=== Analyse de tendance ===")
    trends = monitor.analyze_trend()
    for metric, data in trends.items():
        print(
            f"{metric}: {data['before']:.3f} -> {data['after']:.3f} ({data['change_pct']:+.1f}%)"
        )

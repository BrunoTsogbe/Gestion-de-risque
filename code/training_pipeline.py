"""
Training pipeline for document classification model.
Version: 2.2.1
Last modified: 2024-03-10
Author: ML Engineering Team
"""

import json
import pickle
import warnings
from datetime import datetime

import boto3
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")


class DataLoader:
    """Handles loading of training data from multiple sources."""

    def __init__(self, config_path="config/data_sources.json"):
        with open(config_path) as f:
            self.config = json.load(f)
        self.s3_client = boto3.client("s3")

    def load_from_s3(self, bucket, prefix):
        """Simulate loading data from S3."""
        print(f"Loading data from s3://{bucket}/{prefix}")
        # In reality, this would fetch actual data
        # For simulation, generate synthetic data
        n_samples = 10000
        data = {
            "text": [f"document_{i}" for i in range(n_samples)],
            "document_length": np.random.normal(1450, 200, n_samples),
            "vocabulary_complexity": np.random.uniform(0.1, 0.9, n_samples),
            "template_match": np.random.uniform(0.7, 0.95, n_samples),
            "label": np.random.choice([0, 1, 2, 3], n_samples),
            "source": f"{bucket}/{prefix}",
        }
        return pd.DataFrame(data)

    def load_all_data(self):
        """Load data from all configured sources."""
        all_data = []
        for source in self.config["sources"]:
            df = self.load_from_s3(source["bucket"], source["prefix"])
            all_data.append(df)
        return pd.concat(all_data, ignore_index=True)


class DataAugmentor:
    """Applies data augmentation techniques."""

    def __init__(self, augmentation_config):
        self.config = augmentation_config

    def synonym_replacement(self, text):
        """Replace words with synonyms (simulated)."""
        if np.random.random() < 0.15:  # 15% chance
            words = text.split("_")
            if len(words) > 1:
                idx = np.random.randint(0, len(words))
                words[idx] = "MODIFIED_" + words[idx]
            return "_".join(words)
        return text

    def add_noise_to_features(self, features_df, noise_ratio=0.15):
        """Add noise to a subset of features."""
        mask = np.random.random(len(features_df)) < noise_ratio
        if mask.any():
            # Add multiplicative noise
            noise = np.random.uniform(0.9, 1.1, mask.sum())
            features_df.loc[mask, "document_length"] *= noise
            features_df.loc[mask, "vocabulary_complexity"] *= np.random.uniform(
                0.8, 1.2, mask.sum()
            )
        return features_df

    def augment_dataset(self, data, text_col="text"):
        """Apply all augmentations to dataset."""
        print(f"Applying augmentations to {len(data)} samples")

        # Apply text augmentation
        data[text_col] = data[text_col].apply(self.synonym_replacement)

        # Apply feature noise
        feature_cols = ["document_length", "vocabulary_complexity", "template_match"]
        data[feature_cols] = self.add_noise_to_features(data[feature_cols])

        print("Augmentation completed. Modified samples: ~15%")
        return data


class ModelTrainer:
    """Handles model training and evaluation."""

    def __init__(self, model_params=None):
        if model_params is None:
            model_params = {
                "n_estimators": 200,
                "max_depth": None,
                "min_samples_split": 2,
                "random_state": 42,
            }
        self.model = RandomForestClassifier(**model_params)
        self.scaler = StandardScaler()

    def prepare_features(self, data, feature_cols):
        """Prepare features for training."""
        X = data[feature_cols].values
        y = data["label"].values

        # Scale features
        X_scaled = self.scaler.fit_transform(X)

        return X_scaled, y

    def train(self, X, y):
        """Train the model."""
        print(f"Training on {len(X)} samples...")
        self.model.fit(X, y)
        return self.model

    def evaluate(self, X, y):
        """Evaluate model performance."""
        score = self.model.score(X, y)
        print(f"Model accuracy: {score:.3f}")
        return score


def main():
    """Main training pipeline."""
    print("=" * 60)
    print("Document Classification Model Training Pipeline")
    print(f"Start time: {datetime.now()}")
    print("=" * 60)

    # Configuration
    config = {
        "sources": [
            {"bucket": "prod-documents", "prefix": "2024-Q1/"},
            {"bucket": "ext-dataset-2024", "prefix": "augmented/"},
        ],
        "augmentation": {
            "text_augmentation": True,
            "feature_noise": True,
            "noise_ratio": 0.15,
        },
        "model": {"version": "v2.2", "output_path": "models/model_v2.2.pkl"},
    }

    # Save config
    with open("training_config.json", "w") as f:
        json.dump(config, f, indent=2)

    # Load data
    print("\n[1/4] Loading data...")
    loader = DataLoader()
    data = loader.load_all_data()
    print(f"Loaded {len(data)} total samples")

    # Apply augmentations
    print("\n[2/4] Applying data augmentations...")
    augmentor = DataAugmentor(config["augmentation"])
    augmented_data = augmentor.augment_dataset(data)

    # Prepare features
    print("\n[3/4] Preparing features...")
    feature_cols = ["document_length", "vocabulary_complexity", "template_match"]
    X, y = ModelTrainer().prepare_features(augmented_data, feature_cols)

    # Train model
    print("\n[4/4] Training model...")
    trainer = ModelTrainer()
    model = trainer.train(X, y)

    # Save model
    output_path = config["model"]["output_path"]
    with open(output_path, "wb") as f:
        pickle.dump(
            {
                "model": model,
                "scaler": trainer.scaler,
                "feature_cols": feature_cols,
                "config": config,
                "training_date": datetime.now().isoformat(),
            },
            f,
        )

    print(f"\nModel saved to: {output_path}")
    print(f"Training completed at: {datetime.now()}")
    print("=" * 60)


if __name__ == "__main__":
    main()

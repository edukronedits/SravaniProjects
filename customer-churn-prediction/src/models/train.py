"""Model training module."""

import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import cross_val_score
from src.utils.logger import get_logger
from src.utils.config import settings
from src.utils.helpers import save_model

logger = get_logger(__name__)

def train(X, y, model_type: str = "random_forest"):
    """Train classification model.

    Args:
        X: Feature matrix
        y: Target variable
        model_type: Type of model

    Returns:
        Trained model
    """
    try:
        if model_type == "gradient_boosting":
            model = GradientBoostingClassifier(
                n_estimators=settings.n_estimators,
                max_depth=settings.max_depth,
                learning_rate=settings.learning_rate,
                random_state=settings.random_state,
                verbose=1
            )
        else:
            model = RandomForestClassifier(
                n_estimators=settings.n_estimators,
                max_depth=settings.max_depth,
                random_state=settings.random_state,
                n_jobs=-1,
                verbose=1,
                class_weight={0: 1.0, 1: settings.positive_class_weight}
            )

        model.fit(X, y)

        cv_scores = cross_val_score(model, X, y, cv=5, scoring='roc_auc')
        logger.info(f"Cross-val AUC: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")

        save_model(model, settings.model_path)
        return model

    except Exception as e:
        logger.error(f"Training error: {e}")
        raise

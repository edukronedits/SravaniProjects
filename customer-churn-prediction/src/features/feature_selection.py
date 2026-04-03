"""Feature selection for model."""

import pandas as pd
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from src.utils.logger import get_logger

logger = get_logger(__name__)

def select_features(
    X: pd.DataFrame,
    y: pd.Series,
    k: int = 20
) -> pd.DataFrame:
    """Select top-k features using statistical tests.

    Args:
        X: Feature matrix
        y: Target variable
        k: Number of features to select

    Returns:
        Selected feature subset
    """
    try:
        selector = SelectKBest(f_classif, k=min(k, X.shape[1]))
        X_selected = selector.fit_transform(X, y)

        selected_mask = selector.get_support()
        selected_cols = X.columns[selected_mask].tolist()

        logger.info(f"Selected {len(selected_cols)} features")
        return pd.DataFrame(X_selected, columns=selected_cols)

    except Exception as e:
        logger.error(f"Feature selection error: {e}")
        return X

def get_feature_importance(model, feature_names: list) -> dict:
    """Extract feature importance from trained model.

    Args:
        model: Trained model
        feature_names: Feature names

    Returns:
        Importance dictionary
    """
    if hasattr(model, 'feature_importances_'):
        importance = model.feature_importances_
        return dict(zip(feature_names, importance))
    return {}

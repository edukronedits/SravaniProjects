"""
Evaluation Service for Customer Churn Prediction.

Handles model evaluation, metrics calculation, and performance monitoring.
"""

import logging
import time
from typing import Dict, Optional, Any, List
import numpy as np
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report
)
from src.utils.logger import logger

class EvaluationService:
    """
    Service for evaluating model performance and monitoring metrics.
    """

    def __init__(self):
        self.current_metrics = {}
        self.evaluation_history = []
        self.performance_thresholds = {
            'accuracy': 0.8,
            'precision': 0.75,
            'recall': 0.7,
            'f1': 0.72,
            'auc': 0.8
        }

    async def evaluate_model(self, model_version: Optional[str] = None,
                           test_dataset: Optional[str] = None,
                           metrics: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Evaluate model performance.

        Args:
            model_version: Model version to evaluate.
            test_dataset: Test dataset path.
            metrics: List of metrics to calculate.

        Returns:
            Dict with evaluation results.
        """
        try:
            start_time = time.time()

            # Load test data (mock for now)
            y_true = np.random.randint(0, 2, 1000)
            y_pred = np.random.randint(0, 2, 1000)
            y_prob = np.random.random(1000)

            # Calculate metrics
            evaluation_metrics = self._calculate_metrics(y_true, y_pred, y_prob, metrics)

            evaluation_time = time.time() - start_time

            result = {
                'model_version': model_version or 'current',
                'metrics': evaluation_metrics,
                'evaluation_time': evaluation_time,
                'test_samples': len(y_true)
            }

            # Store in history
            self.evaluation_history.append(result)
            self.current_metrics = evaluation_metrics

            logger.info(f"Model evaluation completed: accuracy={evaluation_metrics.get('accuracy', 0):.3f}")
            return result

        except Exception as e:
            logger.error(f"Error evaluating model: {e}", exc_info=True)
            return {'error': str(e)}

    def _calculate_metrics(self, y_true: np.ndarray, y_pred: np.ndarray,
                          y_prob: np.ndarray, requested_metrics: Optional[List[str]] = None) -> Dict[str, float]:
        """
        Calculate evaluation metrics.

        Args:
            y_true: True labels.
            y_pred: Predicted labels.
            y_prob: Prediction probabilities.
            requested_metrics: Specific metrics to calculate.

        Returns:
            Dict with calculated metrics.
        """
        try:
            metrics = {}

            default_metrics = ['accuracy', 'precision', 'recall', 'f1', 'auc']
            if requested_metrics:
                metrics_to_calc = requested_metrics
            else:
                metrics_to_calc = default_metrics

            for metric in metrics_to_calc:
                if metric == 'accuracy':
                    metrics[metric] = accuracy_score(y_true, y_pred)
                elif metric == 'precision':
                    metrics[metric] = precision_score(y_true, y_pred)
                elif metric == 'recall':
                    metrics[metric] = recall_score(y_true, y_pred)
                elif metric == 'f1':
                    metrics[metric] = f1_score(y_true, y_pred)
                elif metric == 'auc':
                    try:
                        metrics[metric] = roc_auc_score(y_true, y_prob)
                    except:
                        metrics[metric] = 0.5

            return {k: round(v, 4) for k, v in metrics.items()}

        except Exception as e:
            logger.error(f"Error calculating metrics: {e}", exc_info=True)
            return {}

    async def get_current_metrics(self) -> Dict[str, Any]:
        """
        Get current model performance metrics.

        Returns:
            Dict with current metrics.
        """
        try:
            return {
                'metrics': self.current_metrics,
                'last_updated': time.time(),
                'thresholds': self.performance_thresholds
            }
        except Exception as e:
            logger.error(f"Error getting current metrics: {e}", exc_info=True)
            return {}

    async def get_evaluation_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get evaluation history.

        Args:
            limit: Maximum number of records.

        Returns:
            List of evaluation records.
        """
        try:
            return self.evaluation_history[-limit:] if self.evaluation_history else []
        except Exception as e:
            logger.error(f"Error getting evaluation history: {e}", exc_info=True)
            return []

    async def compare_models(self, model_versions: List[str]) -> Dict[str, Any]:
        """
        Compare multiple model versions.

        Args:
            model_versions: List of model versions to compare.

        Returns:
            Dict with comparison results.
        """
        try:
            comparison = {}

            # Get metrics for each version (mock data)
            for version in model_versions:
                comparison[version] = {
                    'accuracy': np.random.uniform(0.75, 0.9),
                    'precision': np.random.uniform(0.7, 0.85),
                    'recall': np.random.uniform(0.65, 0.8),
                    'f1': np.random.uniform(0.7, 0.85)
                }

            # Determine best model
            best_model = max(comparison.keys(),
                           key=lambda v: comparison[v]['f1'])

            return {
                'model_comparison': comparison,
                'best_model': best_model,
                'metric': 'f1_score'
            }

        except Exception as e:
            logger.error(f"Error comparing models: {e}", exc_info=True)
            return {'error': str(e)}

    async def validate_performance(self) -> Dict[str, Any]:
        """
        Validate current model performance against thresholds.

        Returns:
            Dict with validation results.
        """
        try:
            validation = {}
            issues = []

            for metric, threshold in self.performance_thresholds.items():
                current_value = self.current_metrics.get(metric, 0)
                passed = current_value >= threshold
                validation[metric] = {
                    'current': current_value,
                    'threshold': threshold,
                    'passed': passed
                }

                if not passed:
                    issues.append(f"{metric} below threshold: {current_value:.3f} < {threshold}")

            return {
                'validation': validation,
                'all_thresholds_met': len(issues) == 0,
                'issues': issues
            }

        except Exception as e:
            logger.error(f"Error validating performance: {e}", exc_info=True)
            return {'error': str(e)}

    async def check_drift(self) -> Dict[str, Any]:
        """
        Check for model drift.

        Returns:
            Dict with drift detection results.
        """
        try:
            # Simple drift detection (mock)
            drift_score = np.random.uniform(0, 1)
            drift_detected = drift_score > 0.7

            recommendations = []
            if drift_detected:
                recommendations = [
                    "Consider retraining the model",
                    "Monitor data distribution changes",
                    "Validate model performance on recent data"
                ]

            return {
                'drift_detected': drift_detected,
                'drift_score': round(drift_score, 3),
                'recommendations': recommendations
            }

        except Exception as e:
            logger.error(f"Error checking drift: {e}", exc_info=True)
            return {'drift_detected': False, 'drift_score': 0.0, 'recommendations': []}

    def get_performance_report(self) -> Dict[str, Any]:
        """
        Generate a comprehensive performance report.

        Returns:
            Dict with performance report.
        """
        try:
            report = {
                'current_metrics': self.current_metrics,
                'thresholds': self.performance_thresholds,
                'validation': self.validate_performance(),
                'drift_check': self.check_drift(),
                'evaluation_count': len(self.evaluation_history),
                'generated_at': time.time()
            }

            return report

        except Exception as e:
            logger.error(f"Error generating performance report: {e}", exc_info=True)
            return {'error': str(e)}

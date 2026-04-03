"""
Prediction Service for Customer Churn Prediction.

Handles churn prediction logic and model inference.
"""

import logging
import joblib
import numpy as np
from typing import List, Dict, Optional, Any
from pathlib import Path
from src.models.customer_model import CustomerData
from src.models.prediction_model import PredictionResult
from src.utils.logger import logger

class PredictionService:
    """
    Service for making churn predictions using trained ML models.
    """

    def __init__(self):
        self.model = None
        self.feature_processor = None
        self.model_path = Path("models/churn_model.pkl")
        self.processor_path = Path("models/feature_processor.pkl")
        self.required_features = [
            'tenure', 'monthly_charges', 'total_charges', 'contract_type',
            'internet_service', 'payment_method', 'senior_citizen', 'dependents'
        ]

    async def load_model(self):
        """
        Load the trained model and feature processor.
        """
        try:
            if self.model_path.exists():
                self.model = joblib.load(self.model_path)
                logger.info("Model loaded successfully")
            else:
                logger.warning("Model file not found, using mock predictions")

            if self.processor_path.exists():
                self.feature_processor = joblib.load(self.processor_path)
                logger.info("Feature processor loaded successfully")

        except Exception as e:
            logger.error(f"Error loading model: {e}", exc_info=True)

    async def predict_single(self, customer: CustomerData) -> PredictionResult:
        """
        Predict churn for a single customer.

        Args:
            customer: Customer data.

        Returns:
            PredictionResult: Prediction results.
        """
        try:
            # Prepare features
            features = self._prepare_features(customer)

            # Make prediction
            if self.model:
                probability = self.model.predict_proba(features.reshape(1, -1))[0][1]
                prediction = int(probability > 0.5)
            else:
                # Mock prediction
                probability = np.random.random()
                prediction = int(probability > 0.5)

            # Create result
            result = PredictionResult(
                customer_id=customer.customer_id,
                churn_probability=round(float(probability), 4),
                churn_prediction=bool(prediction),
                confidence_score=self._calculate_confidence(probability),
                feature_contributions=self._calculate_feature_contributions(features)
            )

            logger.info(f"Prediction for customer {customer.customer_id}: {probability:.3f}")
            return result

        except Exception as e:
            logger.error(f"Error predicting for customer {customer.customer_id}: {e}", exc_info=True)
            raise

    async def predict_batch(self, customers: List[CustomerData]) -> List[PredictionResult]:
        """
        Predict churn for multiple customers.

        Args:
            customers: List of customer data.

        Returns:
            List[PredictionResult]: List of prediction results.
        """
        try:
            results = []
            for customer in customers:
                result = await self.predict_single(customer)
                results.append(result)

            logger.info(f"Batch prediction completed for {len(results)} customers")
            return results

        except Exception as e:
            logger.error(f"Error in batch prediction: {e}", exc_info=True)
            raise

    def _prepare_features(self, customer: CustomerData) -> np.ndarray:
        """
        Prepare features for prediction.

        Args:
            customer: Customer data.

        Returns:
            np.ndarray: Feature array.
        """
        try:
            # Extract features from customer data
            features = np.array([
                customer.tenure,
                customer.monthly_charges,
                customer.total_charges,
                hash(customer.contract_type) % 100,  # Simple encoding
                hash(customer.internet_service) % 100,
                hash(customer.payment_method) % 100,
                int(customer.senior_citizen),
                int(customer.dependents)
            ])

            # Apply feature processing if available
            if self.feature_processor:
                features = self.feature_processor.transform(features.reshape(1, -1))

            return features.flatten()

        except Exception as e:
            logger.error(f"Error preparing features: {e}", exc_info=True)
            return np.zeros(len(self.required_features))

    def _calculate_confidence(self, probability: float) -> float:
        """
        Calculate prediction confidence score.

        Args:
            probability: Churn probability.

        Returns:
            float: Confidence score.
        """
        try:
            # Confidence based on distance from 0.5 threshold
            confidence = abs(probability - 0.5) * 2
            return round(confidence, 3)
        except Exception:
            return 0.5

    def _calculate_feature_contributions(self, features: np.ndarray) -> Dict[str, float]:
        """
        Calculate feature contributions to prediction.

        Args:
            features: Feature array.

        Returns:
            Dict with feature contributions.
        """
        try:
            # Simple contribution calculation (placeholder)
            contributions = {}
            for i, feature_name in enumerate(self.required_features):
                if i < len(features):
                    contributions[feature_name] = float(features[i] * 0.1)  # Mock contribution

            return contributions

        except Exception as e:
            logger.error(f"Error calculating contributions: {e}", exc_info=True)
            return {}

    async def explain_prediction(self, customer: CustomerData) -> Dict[str, Any]:
        """
        Explain churn prediction for a customer.

        Args:
            customer: Customer data.

        Returns:
            Dict with prediction explanation.
        """
        try:
            features = self._prepare_features(customer)
            contributions = self._calculate_feature_contributions(features)

            # Identify key factors
            key_factors = sorted(contributions.items(), key=lambda x: abs(x[1]), reverse=True)[:3]

            return {
                "feature_importance": contributions,
                "key_factors": [factor[0] for factor in key_factors],
                "explanation": f"Churn prediction based on {len(contributions)} features"
            }

        except Exception as e:
            logger.error(f"Error explaining prediction: {e}", exc_info=True)
            return {"error": str(e)}

    def get_required_features(self) -> List[str]:
        """
        Get list of required features for prediction.

        Returns:
            List[str]: Required features.
        """
        return self.required_features.copy()

    async def get_model_info(self) -> Dict[str, Any]:
        """
        Get information about the current model.

        Returns:
            Dict with model information.
        """
        try:
            return {
                "model_loaded": self.model is not None,
                "feature_processor_loaded": self.feature_processor is not None,
                "required_features": self.required_features,
                "model_type": "RandomForestClassifier" if self.model else "Mock"
            }
        except Exception as e:
            logger.error(f"Error getting model info: {e}", exc_info=True)
            return {"error": str(e)}

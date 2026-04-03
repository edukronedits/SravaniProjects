"""
Training Service for Customer Churn Prediction.

Handles model training, validation, and deployment.
"""

import logging
import uuid
import time
from pathlib import Path
from typing import Dict, Optional, Any, List
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from src.utils.logger import logger

class TrainingService:
    """
    Service for training and managing churn prediction models.
    """

    def __init__(self):
        self.models_dir = Path("models")
        self.models_dir.mkdir(exist_ok=True)
        self.training_jobs = {}

    async def validate_dataset(self, dataset_path: str) -> bool:
        """
        Validate training dataset.

        Args:
            dataset_path: Path to dataset file.

        Returns:
            bool: True if dataset is valid.
        """
        try:
            if not Path(dataset_path).exists():
                return False

            # Load and validate dataset
            df = pd.read_csv(dataset_path)

            required_columns = ['tenure', 'monthly_charges', 'total_charges', 'churn']
            missing_columns = [col for col in required_columns if col not in df.columns]

            if missing_columns:
                logger.error(f"Missing required columns: {missing_columns}")
                return False

            if len(df) < 100:
                logger.error("Dataset too small for training")
                return False

            return True

        except Exception as e:
            logger.error(f"Error validating dataset: {e}", exc_info=True)
            return False

    async def start_training(self, request: Dict[str, Any]) -> str:
        """
        Start a model training job.

        Args:
            request: Training configuration.

        Returns:
            str: Training job ID.
        """
        try:
            training_id = str(uuid.uuid4())

            self.training_jobs[training_id] = {
                'status': 'queued',
                'request': request,
                'start_time': time.time(),
                'progress': 0
            }

            logger.info(f"Training job {training_id} started")
            return training_id

        except Exception as e:
            logger.error(f"Error starting training: {e}", exc_info=True)
            raise

    async def run_training(self, training_id: str):
        """
        Execute model training.

        Args:
            training_id: Training job identifier.
        """
        try:
            if training_id not in self.training_jobs:
                logger.error(f"Training job {training_id} not found")
                return

            job = self.training_jobs[training_id]
            job['status'] = 'running'

            # Load dataset
            df = pd.read_csv(job['request']['dataset_path'])

            # Prepare features and target
            feature_columns = [col for col in df.columns if col != job['request']['target_column']]
            X = df[feature_columns]
            y = df[job['request']['target_column']]

            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=job['request']['test_size'], random_state=job['request']['random_state']
            )

            # Train model
            model = RandomForestClassifier(random_state=42)
            model.fit(X_train, y_train)

            # Evaluate
            y_pred = model.predict(X_test)
            metrics = {
                'accuracy': accuracy_score(y_test, y_pred),
                'precision': precision_score(y_test, y_pred),
                'recall': recall_score(y_test, y_pred),
                'f1': f1_score(y_test, y_pred)
            }

            # Save model
            model_path = self.models_dir / f"model_{training_id}.pkl"
            joblib.dump(model, model_path)

            # Update job status
            job['status'] = 'completed'
            job['metrics'] = metrics
            job['model_path'] = str(model_path)
            job['end_time'] = time.time()

            logger.info(f"Training job {training_id} completed: accuracy={metrics['accuracy']:.3f}")

        except Exception as e:
            logger.error(f"Error running training {training_id}: {e}", exc_info=True)
            if training_id in self.training_jobs:
                self.training_jobs[training_id]['status'] = 'failed'
                self.training_jobs[training_id]['error'] = str(e)

    async def get_training_status(self, training_id: str) -> Optional[Dict[str, Any]]:
        """
        Get status of a training job.

        Args:
            training_id: Training job identifier.

        Returns:
            Dict with training status.
        """
        try:
            if training_id not in self.training_jobs:
                return None

            job = self.training_jobs[training_id]
            return {
                'training_id': training_id,
                'status': job['status'],
                'progress': job.get('progress', 0),
                'start_time': job.get('start_time'),
                'end_time': job.get('end_time'),
                'metrics': job.get('metrics'),
                'error': job.get('error')
            }

        except Exception as e:
            logger.error(f"Error getting training status: {e}", exc_info=True)
            return None

    async def start_retraining(self) -> str:
        """
        Start model retraining with new data.

        Returns:
            str: Training job ID.
        """
        try:
            # Use default dataset for retraining
            request = {
                'dataset_path': 'data/churn_data.csv',
                'target_column': 'churn',
                'test_size': 0.2,
                'random_state': 42
            }

            return await self.start_training(request)

        except Exception as e:
            logger.error(f"Error starting retraining: {e}", exc_info=True)
            raise

    async def run_retraining(self, training_id: str):
        """
        Execute model retraining.

        Args:
            training_id: Training job identifier.
        """
        # Same as run_training for now
        await self.run_training(training_id)

    async def validate_model(self, training_id: str) -> Dict[str, Any]:
        """
        Validate a trained model.

        Args:
            training_id: Training job identifier.

        Returns:
            Dict with validation results.
        """
        try:
            job = self.training_jobs.get(training_id)
            if not job or job['status'] != 'completed':
                raise ValueError(f"Training job {training_id} not completed")

            metrics = job['metrics']

            # Validation thresholds
            thresholds = {
                'accuracy': 0.7,
                'precision': 0.65,
                'recall': 0.6,
                'f1': 0.62
            }

            validation = {}
            all_passed = True

            for metric, threshold in thresholds.items():
                passed = metrics.get(metric, 0) >= threshold
                validation[metric] = {
                    'value': metrics[metric],
                    'threshold': threshold,
                    'passed': passed
                }
                if not passed:
                    all_passed = False

            return {
                'validation': validation,
                'all_passed': all_passed,
                'recommendations': [] if all_passed else ['Consider model improvements']
            }

        except Exception as e:
            logger.error(f"Error validating model: {e}", exc_info=True)
            return {'error': str(e)}

    async def deploy_model(self, training_id: str) -> Dict[str, Any]:
        """
        Deploy a trained model.

        Args:
            training_id: Training job identifier.

        Returns:
            Dict with deployment information.
        """
        try:
            job = self.training_jobs.get(training_id)
            if not job or job['status'] != 'completed':
                raise ValueError(f"Training job {training_id} not ready for deployment")

            # Copy model to production location
            prod_path = self.models_dir / "churn_model.pkl"
            import shutil
            shutil.copy(job['model_path'], prod_path)

            return {
                'model_path': str(prod_path),
                'version': training_id,
                'deployed_at': time.time()
            }

        except Exception as e:
            logger.error(f"Error deploying model: {e}", exc_info=True)
            return {'error': str(e)}

    async def get_training_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get training history.

        Args:
            limit: Maximum number of records.

        Returns:
            List of training records.
        """
        try:
            history = []
            for job_id, job in list(self.training_jobs.items())[-limit:]:
                history.append({
                    'training_id': job_id,
                    'status': job['status'],
                    'start_time': job.get('start_time'),
                    'metrics': job.get('metrics')
                })

            return history

        except Exception as e:
            logger.error(f"Error getting training history: {e}", exc_info=True)
            return []

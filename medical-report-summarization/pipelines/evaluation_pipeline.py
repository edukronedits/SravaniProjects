"""
Evaluation pipeline for summarization quality assessment.

Runs comprehensive evaluation of generated summaries.
"""

import logging
from typing import List, dict
from app.services.evaluation_service import EvaluationService
from app.utils.logger import logger

def run_evaluation_pipeline(reference_text: str, generated_summary: str) -> dict:
    """
    Run the complete evaluation pipeline on a single summary.

    Args:
        reference_text: Original text.
        generated_summary: Generated summary.

    Returns:
        dict: Evaluation results.
    """
    try:
        evaluator = EvaluationService()

        # Run evaluation
        scores = evaluator.evaluate_summary(reference_text, generated_summary)

        # Add additional metrics
        scores['summary_length_ratio'] = len(generated_summary) / len(reference_text) if reference_text else 0
        scores['word_count_ratio'] = len(generated_summary.split()) / len(reference_text.split()) if reference_text else 0

        logger.log_evaluation(scores)

        return scores

    except Exception as e:
        logger.error(f"Error in evaluation pipeline: {e}", exc_info=True)
        return {"error": str(e)}

def run_batch_evaluation(evaluations: List[dict]) -> List[dict]:
    """
    Run evaluation on multiple summary pairs.

    Args:
        evaluations: List of dicts with 'reference' and 'summary' keys.

    Returns:
        List[dict]: List of evaluation results.
    """
    try:
        evaluator = EvaluationService()
        results = evaluator.batch_evaluate(evaluations)

        logger.info(f"Batch evaluation completed for {len(results)} summaries")

        return results

    except Exception as e:
        logger.error(f"Error in batch evaluation: {e}", exc_info=True)
        return []

def compare_models(model_outputs: dict) -> dict:
    """
    Compare outputs from different summarization models.

    Args:
        model_outputs: Dict with model names as keys and summary lists as values.

    Returns:
        dict: Comparison results.
    """
    try:
        comparison = {}

        # For each model, calculate average scores
        for model_name, summaries in model_outputs.items():
            if not summaries:
                continue

            total_scores = {}
            count = 0

            for summary_data in summaries:
                reference = summary_data.get('reference', '')
                summary = summary_data.get('summary', '')

                scores = run_evaluation_pipeline(reference, summary)

                for metric, score in scores.items():
                    if isinstance(score, (int, float)):
                        total_scores[metric] = total_scores.get(metric, 0) + score

                count += 1

            # Calculate averages
            averages = {metric: total / count for metric, total in total_scores.items()}
            comparison[model_name] = {
                "average_scores": averages,
                "sample_count": count
            }

        logger.info(f"Model comparison completed for {len(comparison)} models")
        return comparison

    except Exception as e:
        logger.error(f"Error comparing models: {e}", exc_info=True)
        return {"error": str(e)}

def generate_evaluation_report(evaluation_results: List[dict]) -> dict:
    """
    Generate a comprehensive evaluation report.

    Args:
        evaluation_results: List of evaluation result dictionaries.

    Returns:
        dict: Evaluation report.
    """
    try:
        if not evaluation_results:
            return {"error": "No evaluation results provided"}

        # Aggregate statistics
        metrics = {}
        total_count = len(evaluation_results)

        for result in evaluation_results:
            for metric, value in result.items():
                if isinstance(value, (int, float)):
                    if metric not in metrics:
                        metrics[metric] = []
                    metrics[metric].append(value)

        # Calculate summary statistics
        report = {
            "total_evaluations": total_count,
            "metrics_summary": {}
        }

        for metric, values in metrics.items():
            report["metrics_summary"][metric] = {
                "mean": sum(values) / len(values),
                "min": min(values),
                "max": max(values),
                "std_dev": (sum((x - sum(values)/len(values))**2 for x in values) / len(values))**0.5
            }

        # Add quality distribution
        if "validation_score" in metrics:
            scores = metrics["validation_score"]
            report["quality_distribution"] = {
                "high_quality": sum(1 for s in scores if s >= 0.8),
                "medium_quality": sum(1 for s in scores if 0.6 <= s < 0.8),
                "low_quality": sum(1 for s in scores if s < 0.6)
            }

        logger.info(f"Evaluation report generated for {total_count} evaluations")
        return report

    except Exception as e:
        logger.error(f"Error generating evaluation report: {e}", exc_info=True)
        return {"error": str(e)}

def validate_evaluation_input(reference: str, summary: str) -> bool:
    """
    Validate inputs for evaluation.

    Args:
        reference: Reference text.
        summary: Generated summary.

    Returns:
        bool: True if inputs are valid.
    """
    try:
        if not reference or not summary:
            return False

        if len(reference) < len(summary):
            logger.warning("Summary is longer than reference text")

        return True

    except Exception as e:
        logger.error(f"Error validating evaluation input: {e}", exc_info=True)
        return False

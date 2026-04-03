"""
Clinical accuracy evaluation for medical summarization.

Assesses how well summaries preserve clinically important information.
"""

import logging
import re
from typing import List, str, Set
from app.utils.logger import logger

class ClinicalAccuracyEvaluator:
    """
    Evaluates clinical accuracy of medical summaries.
    """

    def __init__(self):
        # Clinical keywords and patterns
        self.clinical_keywords = {
            'vital_signs': ['blood pressure', 'heart rate', 'temperature', 'respiratory rate', 'oxygen saturation'],
            'symptoms': ['pain', 'fever', 'cough', 'nausea', 'vomiting', 'dizziness', 'headache'],
            'diagnoses': ['pneumonia', 'infection', 'fracture', 'stroke', 'heart attack', 'diabetes'],
            'medications': ['aspirin', 'insulin', 'antibiotics', 'painkillers', 'blood thinners'],
            'procedures': ['surgery', 'biopsy', 'x-ray', 'mri', 'ct scan', 'blood test'],
            'outcomes': ['stable', 'critical', 'improving', 'declining', 'discharged']
        }

        self.critical_patterns = [
            r'\d{2,3}/\d{2,3}',  # Blood pressure
            r'\d{2,3}\s*bpm',    # Heart rate
            r'\d{2,3}\.?\d*\s*°?[CF]',  # Temperature
            r'\d+\s*mg',         # Medication doses
            r'\d+\s*units'       # Insulin units
        ]

    def extract_clinical_entities(self, text: str) -> dict:
        """
        Extract clinical entities from text.

        Args:
            text: Input text.

        Returns:
            dict: Extracted clinical entities.
        """
        try:
            text_lower = text.lower()
            entities = {}

            for category, keywords in self.clinical_keywords.items():
                found = []
                for keyword in keywords:
                    if keyword in text_lower:
                        found.append(keyword)
                entities[category] = found

            # Extract critical patterns
            critical_info = []
            for pattern in self.critical_patterns:
                matches = re.findall(pattern, text, re.IGNORECASE)
                critical_info.extend(matches)

            entities['critical_values'] = list(set(critical_info))

            return entities

        except Exception as e:
            logger.error(f"Error extracting clinical entities: {e}", exc_info=True)
            return {}

    def calculate_clinical_preservation(self, reference: str, summary: str) -> float:
        """
        Calculate how well clinical information is preserved in the summary.

        Args:
            reference: Original text.
            summary: Summary text.

        Returns:
            float: Preservation score (0-1).
        """
        try:
            ref_entities = self.extract_clinical_entities(reference)
            sum_entities = self.extract_clinical_entities(summary)

            total_ref_entities = sum(len(entities) for entities in ref_entities.values())
            if total_ref_entities == 0:
                return 1.0  # No clinical entities to preserve

            preserved = 0
            for category in ref_entities:
                ref_set = set(ref_entities[category])
                sum_set = set(sum_entities.get(category, []))
                preserved += len(ref_set.intersection(sum_set))

            score = preserved / total_ref_entities
            return min(1.0, score)

        except Exception as e:
            logger.error(f"Error calculating clinical preservation: {e}", exc_info=True)
            return 0.0

    def check_critical_info_omission(self, reference: str, summary: str) -> dict:
        """
        Check for omission of critical clinical information.

        Args:
            reference: Original text.
            summary: Summary text.

        Returns:
            dict: Omission analysis.
        """
        try:
            ref_entities = self.extract_clinical_entities(reference)
            sum_entities = self.extract_clinical_entities(summary)

            omissions = {}
            for category, ref_items in ref_entities.items():
                sum_items = sum_entities.get(category, [])
                omitted = set(ref_items) - set(sum_items)
                if omitted:
                    omissions[category] = list(omitted)

            return {
                "omitted_entities": omissions,
                "omission_count": sum(len(items) for items in omissions.values()),
                "has_critical_omissions": len(omissions.get('critical_values', [])) > 0
            }

        except Exception as e:
            logger.error(f"Error checking critical info omission: {e}", exc_info=True)
            return {"omitted_entities": {}, "omission_count": 0, "has_critical_omissions": False}

def score(reference: str, summary: str) -> float:
    """
    Calculate clinical accuracy score.

    Args:
        reference: Reference text.
        summary: Generated text.

    Returns:
        float: Clinical accuracy score.
    """
    try:
        evaluator = ClinicalAccuracyEvaluator()
        preservation_score = evaluator.calculate_clinical_preservation(reference, summary)

        # Weight preservation heavily
        score = preservation_score * 0.8

        # Penalize critical omissions
        omission_analysis = evaluator.check_critical_info_omission(reference, summary)
        if omission_analysis["has_critical_omissions"]:
            score *= 0.5  # Significant penalty

        logger.debug(f"Clinical accuracy score: {score:.3f}")
        return score

    except Exception as e:
        logger.error(f"Error calculating clinical accuracy: {e}", exc_info=True)
        return 0.0

def detailed_evaluation(reference: str, summary: str) -> dict:
    """
    Perform detailed clinical accuracy evaluation.

    Args:
        reference: Reference text.
        summary: Generated text.

    Returns:
        dict: Detailed evaluation results.
    """
    try:
        evaluator = ClinicalAccuracyEvaluator()

        return {
            "preservation_score": evaluator.calculate_clinical_preservation(reference, summary),
            "omission_analysis": evaluator.check_critical_info_omission(reference, summary),
            "extracted_entities_reference": evaluator.extract_clinical_entities(reference),
            "extracted_entities_summary": evaluator.extract_clinical_entities(summary)
        }

    except Exception as e:
        logger.error(f"Error in detailed clinical evaluation: {e}", exc_info=True)
        return {
            "preservation_score": 0.0,
            "omission_analysis": {"omitted_entities": {}, "omission_count": 0, "has_critical_omissions": False},
            "extracted_entities_reference": {},
            "extracted_entities_summary": {}
        }

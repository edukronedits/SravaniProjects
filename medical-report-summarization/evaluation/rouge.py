"""
ROUGE evaluation metric for summarization.

Implements ROUGE (Recall-Oriented Understudy for Gisting Evaluation) metrics.
"""

import logging
from typing import List, str
from collections import Counter
from app.utils.logger import logger

def calculate_rouge_n(reference: str, hypothesis: str, n: int = 1) -> dict:
    """
    Calculate ROUGE-N score.

    Args:
        reference: Reference text.
        hypothesis: Generated text.
        n: N-gram size.

    Returns:
        dict: ROUGE scores.
    """
    try:
        # Tokenize
        ref_tokens = reference.lower().split()
        hyp_tokens = hypothesis.lower().split()

        # Generate n-grams
        ref_ngrams = [tuple(ref_tokens[i:i+n]) for i in range(len(ref_tokens)-n+1)]
        hyp_ngrams = [tuple(hyp_tokens[i:i+n]) for i in range(len(hyp_tokens)-n+1)]

        if not ref_ngrams:
            return {"precision": 0.0, "recall": 0.0, "f1": 0.0}

        # Count matches
        ref_counts = Counter(ref_ngrams)
        hyp_counts = Counter(hyp_ngrams)

        # Calculate overlap
        overlap = 0
        for ngram in hyp_counts:
            overlap += min(hyp_counts[ngram], ref_counts.get(ngram, 0))

        precision = overlap / len(hyp_ngrams) if hyp_ngrams else 0
        recall = overlap / len(ref_ngrams) if ref_ngrams else 0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0

        return {
            "precision": precision,
            "recall": recall,
            "f1": f1
        }

    except Exception as e:
        logger.error(f"Error calculating ROUGE-{n}: {e}", exc_info=True)
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}

def calculate_rouge_l(reference: str, hypothesis: str) -> dict:
    """
    Calculate ROUGE-L score (longest common subsequence).

    Args:
        reference: Reference text.
        hypothesis: Generated text.

    Returns:
        dict: ROUGE-L scores.
    """
    try:
        ref_tokens = reference.lower().split()
        hyp_tokens = hypothesis.lower().split()

        # Dynamic programming for LCS
        m, n = len(ref_tokens), len(hyp_tokens)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if ref_tokens[i-1] == hyp_tokens[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])

        lcs_length = dp[m][n]

        precision = lcs_length / n if n > 0 else 0
        recall = lcs_length / m if m > 0 else 0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0

        return {
            "precision": precision,
            "recall": recall,
            "f1": f1
        }

    except Exception as e:
        logger.error(f"Error calculating ROUGE-L: {e}", exc_info=True)
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}

def score(reference: str, hypothesis: str) -> float:
    """
    Calculate overall ROUGE score (average of ROUGE-1 and ROUGE-2 F1).

    Args:
        reference: Reference text.
        hypothesis: Generated text.

    Returns:
        float: ROUGE score.
    """
    try:
        rouge1 = calculate_rouge_n(reference, hypothesis, 1)
        rouge2 = calculate_rouge_n(reference, hypothesis, 2)

        # Average F1 scores
        score = (rouge1["f1"] + rouge2["f1"]) / 2

        logger.debug(f"ROUGE score calculated: {score:.3f}")
        return score

    except Exception as e:
        logger.error(f"Error calculating ROUGE score: {e}", exc_info=True)
        return 0.0

def detailed_score(reference: str, hypothesis: str) -> dict:
    """
    Calculate detailed ROUGE scores.

    Args:
        reference: Reference text.
        hypothesis: Generated text.

    Returns:
        dict: Detailed ROUGE scores.
    """
    try:
        rouge1 = calculate_rouge_n(reference, hypothesis, 1)
        rouge2 = calculate_rouge_n(reference, hypothesis, 2)
        rougel = calculate_rouge_l(reference, hypothesis)

        return {
            "rouge1": rouge1,
            "rouge2": rouge2,
            "rougel": rougel,
            "average_f1": (rouge1["f1"] + rouge2["f1"] + rougel["f1"]) / 3
        }

    except Exception as e:
        logger.error(f"Error calculating detailed ROUGE scores: {e}", exc_info=True)
        return {
            "rouge1": {"precision": 0.0, "recall": 0.0, "f1": 0.0},
            "rouge2": {"precision": 0.0, "recall": 0.0, "f1": 0.0},
            "rougel": {"precision": 0.0, "recall": 0.0, "f1": 0.0},
            "average_f1": 0.0
        }

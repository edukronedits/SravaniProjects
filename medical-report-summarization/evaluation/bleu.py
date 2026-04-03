"""
BLEU evaluation metric for summarization.

Implements BLEU (Bilingual Evaluation Understudy) metrics adapted for summarization.
"""

import logging
import math
from typing import List, str
from collections import Counter
from app.utils.logger import logger

def calculate_bleu(reference: str, hypothesis: str, n: int = 4) -> float:
    """
    Calculate BLEU score.

    Args:
        reference: Reference text.
        hypothesis: Generated text.
        n: Maximum n-gram order.

    Returns:
        float: BLEU score.
    """
    try:
        ref_tokens = reference.lower().split()
        hyp_tokens = hypothesis.lower().split()

        if not hyp_tokens:
            return 0.0

        # Calculate precision for each n-gram order
        precisions = []
        for i in range(1, min(n, len(hyp_tokens)) + 1):
            hyp_ngrams = [tuple(hyp_tokens[j:j+i]) for j in range(len(hyp_tokens)-i+1)]
            ref_ngrams = [tuple(ref_tokens[j:j+i]) for j in range(len(ref_tokens)-i+1)]

            hyp_counts = Counter(hyp_ngrams)
            ref_counts = Counter(ref_ngrams)

            clipped_counts = {}
            for ngram in hyp_counts:
                clipped_counts[ngram] = min(hyp_counts[ngram], ref_counts.get(ngram, 0))

            precision = sum(clipped_counts.values()) / len(hyp_ngrams) if hyp_ngrams else 0
            precisions.append(precision)

        if not precisions:
            return 0.0

        # Geometric mean of precisions
        if 0 in precisions:
            return 0.0

        geometric_mean = math.exp(sum(math.log(p) for p in precisions) / len(precisions))

        # Brevity penalty
        hyp_len = len(hyp_tokens)
        ref_len = len(ref_tokens)
        if hyp_len > ref_len:
            brevity_penalty = 1.0
        else:
            brevity_penalty = math.exp(1 - ref_len / hyp_len) if hyp_len > 0 else 0

        bleu_score = brevity_penalty * geometric_mean

        return bleu_score

    except Exception as e:
        logger.error(f"Error calculating BLEU: {e}", exc_info=True)
        return 0.0

def score(reference: str, hypothesis: str) -> float:
    """
    Calculate BLEU score with default parameters.

    Args:
        reference: Reference text.
        hypothesis: Generated text.

    Returns:
        float: BLEU score.
    """
    try:
        score = calculate_bleu(reference, hypothesis)
        logger.debug(f"BLEU score calculated: {score:.3f}")
        return score
    except Exception as e:
        logger.error(f"Error calculating BLEU score: {e}", exc_info=True)
        return 0.0

def calculate_bleu_variants(reference: str, hypothesis: str) -> dict:
    """
    Calculate BLEU scores with different n-gram orders.

    Args:
        reference: Reference text.
        hypothesis: Generated text.

    Returns:
        dict: BLEU scores for different n-grams.
    """
    try:
        scores = {}
        for n in range(1, 5):
            scores[f"bleu_{n}"] = calculate_bleu(reference, hypothesis, n)

        scores["bleu_avg"] = sum(scores.values()) / len(scores)

        return scores

    except Exception as e:
        logger.error(f"Error calculating BLEU variants: {e}", exc_info=True)
        return {f"bleu_{i}": 0.0 for i in range(1, 5)} | {"bleu_avg": 0.0}

def compare_bleu_scores(references: List[str], hypotheses: List[str]) -> dict:
    """
    Compare BLEU scores across multiple reference-hypothesis pairs.

    Args:
        references: List of reference texts.
        hypotheses: List of hypothesis texts.

    Returns:
        dict: Statistics of BLEU scores.
    """
    try:
        if len(references) != len(hypotheses):
            raise ValueError("References and hypotheses must have the same length")

        scores = []
        for ref, hyp in zip(references, hypotheses):
            score_val = calculate_bleu(ref, hyp)
            scores.append(score_val)

        if not scores:
            return {"mean": 0.0, "min": 0.0, "max": 0.0, "std": 0.0}

        mean_score = sum(scores) / len(scores)
        min_score = min(scores)
        max_score = max(scores)
        variance = sum((x - mean_score) ** 2 for x in scores) / len(scores)
        std_score = math.sqrt(variance)

        return {
            "mean": mean_score,
            "min": min_score,
            "max": max_score,
            "std": std_score,
            "count": len(scores)
        }

    except Exception as e:
        logger.error(f"Error comparing BLEU scores: {e}", exc_info=True)
        return {"mean": 0.0, "min": 0.0, "max": 0.0, "std": 0.0, "count": 0}

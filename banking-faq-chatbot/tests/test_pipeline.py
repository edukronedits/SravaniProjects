"""
Pipeline tests for the Banking FAQ Chatbot.

Tests the data processing pipelines.
"""

import pytest
import os
import tempfile
from app.pipelines.preprocess import clean_faq_text, split_faq_into_qa_pairs, validate_faq_pair
from app.pipelines.embedding_pipeline import build_index_from_csv

def test_clean_faq_text():
    """Test cleaning FAQ text."""
    dirty_text = "  What is APR???   It's complicated!  "
    cleaned = clean_faq_text(dirty_text)
    assert cleaned == "what is apr its complicated"

def test_clean_faq_text_special_chars():
    """Test cleaning text with special characters."""
    text = "What is A&P&R? It's 5% rate!"
    cleaned = clean_faq_text(text)
    assert "apr" in cleaned
    assert "%" not in cleaned

def test_split_faq_into_qa_pairs():
    """Test splitting FAQ content into Q&A pairs."""
    content = "Q: What is interest? A: Cost of borrowing. Q: What is APR? A: Annual rate."
    pairs = split_faq_into_qa_pairs(content)
    assert len(pairs) == 2
    assert pairs[0]["question"] == "What is interest?"
    assert pairs[0]["answer"] == "Cost of borrowing."

def test_split_faq_empty_content():
    """Test splitting empty FAQ content."""
    pairs = split_faq_into_qa_pairs("")
    assert pairs == []

def test_validate_faq_pair_valid():
    """Test validating a valid FAQ pair."""
    pair = {"question": "What is interest?", "answer": "The cost of borrowing money."}
    assert validate_faq_pair(pair) == True

def test_validate_faq_pair_missing_key():
    """Test validating FAQ pair with missing key."""
    pair = {"question": "What is interest?"}
    assert validate_faq_pair(pair) == False

def test_validate_faq_pair_empty_answer():
    """Test validating FAQ pair with empty answer."""
    pair = {"question": "What is interest?", "answer": ""}
    assert validate_faq_pair(pair) == False

def test_validate_faq_pair_short_question():
    """Test validating FAQ pair with too short question."""
    pair = {"question": "Hi", "answer": "Hello there"}
    assert validate_faq_pair(pair) == False

def test_build_index_from_csv_missing_file():
    """Test building index from missing CSV file."""
    with pytest.raises(FileNotFoundError):
        build_index_from_csv("nonexistent.csv")

def test_build_index_from_csv_empty():
    """Test building index from empty CSV file."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write("question,answer
")
        temp_path = f.name

    try:
        count = build_index_from_csv(temp_path)
        assert count == 0
    finally:
        os.unlink(temp_path)

def test_build_index_from_csv_valid():
    """Test building index from valid CSV file."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write("question,answer
")
        f.write("What is interest?,Cost of borrowing
")
        f.write("What is APR?,Annual Percentage Rate
")
        temp_path = f.name

    try:
        count = build_index_from_csv(temp_path)
        assert count == 2
    finally:
        os.unlink(temp_path)

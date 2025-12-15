"""
Utility functions for AI Evaluation App
"""
import json
import re
from typing import Dict, Any, Optional


def extract_json_from_response(text: str) -> Optional[Dict[str, Any]]:
    """
    Extract JSON from AI response, handling markdown code blocks
    
    Args:
        text: Raw response text from AI
        
    Returns:
        Parsed JSON dict or None if parsing fails
    """
    try:
        # Try direct parsing first
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    
    # Try to extract from markdown code block
    json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', text, re.DOTALL)
    if json_match:
        try:
            return json.loads(json_match.group(1))
        except json.JSONDecodeError:
            pass
    
    # Try to find JSON object in text
    json_match = re.search(r'\{.*\}', text, re.DOTALL)
    if json_match:
        try:
            return json.loads(json_match.group(0))
        except json.JSONDecodeError:
            pass
    
    return None


def validate_questions_response(data: Dict[str, Any]) -> bool:
    """
    Validate that the AI response contains valid multiple choice questions
    
    Args:
        data: Parsed JSON data
        
    Returns:
        True if valid, False otherwise
    """
    if not isinstance(data, dict):
        return False
    
    if "questions" not in data:
        return False
    
    questions = data["questions"]
    if not isinstance(questions, list) or len(questions) != 5:
        return False
    
    for q in questions:
        if not isinstance(q, dict):
            return False
        
        # Check required fields
        if "question" not in q or "options" not in q or "correct_answer" not in q:
            return False
        
        if not q["question"]:
            return False
        
        # Validate options
        options = q["options"]
        if not isinstance(options, dict):
            return False
        
        # Must have options A, B, C, D
        if set(options.keys()) != {"A", "B", "C", "D"}:
            return False
        
        # All options must have text
        for option_text in options.values():
            if not option_text or not isinstance(option_text, str):
                return False
        
        # Correct answer must be A, B, C, or D
        if q["correct_answer"] not in ["A", "B", "C", "D"]:
            return False
    
    return True


def validate_evaluation_response(data: Dict[str, Any]) -> bool:
    """
    Validate that the AI response contains valid evaluation
    
    Args:
        data: Parsed JSON data
        
    Returns:
        True if valid, False otherwise
    """
    if not isinstance(data, dict):
        return False
    
    if "is_correct" not in data or "feedback" not in data:
        return False
    
    if not isinstance(data["is_correct"], bool):
        return False
    
    if not isinstance(data["feedback"], str) or not data["feedback"]:
        return False
    
    return True


def truncate_text(text: str, max_length: int = 3000) -> str:
    """
    Truncate text to maximum length for AI processing
    
    Args:
        text: Text to truncate
        max_length: Maximum length in characters
        
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."

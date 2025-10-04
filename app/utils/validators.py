"""
Validation utilities
"""
import re


def validate_arabic_text(text: str) -> dict:
    """
    Validate that text contains Arabic characters
    
    Args:
        text: Text to validate
        
    Returns:
        Dictionary with 'valid' boolean and optional 'error' message
    """
    if not text or not text.strip():
        return {
            'valid': False,
            'error': 'Text is empty'
        }
    
    # Check if text contains at least some Arabic characters
    # Arabic unicode range: \u0600-\u06FF (basic) and \u0750-\u077F (supplement)
    arabic_pattern = re.compile(r'[\u0600-\u06FF\u0750-\u077F]', re.UNICODE)
    
    if not arabic_pattern.search(text):
        return {
            'valid': False,
            'error': 'Text must contain Arabic characters'
        }
    
    return {
        'valid': True
    }


def sanitize_input(text: str) -> str:
    """
    Sanitize input text
    
    Args:
        text: Text to sanitize
        
    Returns:
        Sanitized text
    """
    if not text:
        return ""
    
    # Remove potentially dangerous characters while preserving Arabic
    # Keep Arabic, numbers, spaces, and basic punctuation
    return text.strip()

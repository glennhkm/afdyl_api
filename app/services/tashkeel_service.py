"""
Tashkeel service for vocalizing Arabic text
"""
import mishkal.tashkeel
import re


class TashkeelService:
    """Service for adding tashkeel (diacritics) to Arabic text"""
    
    def __init__(self):
        """Initialize the tashkeel service"""
        pass
    
    def vocalize(self, text: str, strip_harakat: bool = False) -> str:
        """
        Add tashkeel to Arabic text
        
        Args:
            text: Arabic text without harakat
            strip_harakat: If True, remove existing harakat before processing
            
        Returns:
            Vocalized Arabic text with harakat
        """
        if not text:
            return ""
        
        # Remove existing harakat if requested
        if strip_harakat:
            text = self._strip_harakat(text)
        
        # Create a new instance for each request to avoid threading issues
        vocalizer = mishkal.tashkeel.TashkeelClass()
        
        # Apply tashkeel
        vocalized = vocalizer.tashkeel(text)
        
        # Clean up the result
        vocalized = vocalized.strip()
        
        return vocalized
    
    def _strip_harakat(self, text: str) -> str:
        """
        Remove existing Arabic diacritics from text
        
        Args:
            text: Arabic text with harakat
            
        Returns:
            Text without harakat
        """
        # Arabic diacritics unicode range
        harakat_pattern = re.compile(
            r'[\u064B-\u065F\u0670]',  # Arabic diacritics
            re.UNICODE
        )
        return harakat_pattern.sub('', text)

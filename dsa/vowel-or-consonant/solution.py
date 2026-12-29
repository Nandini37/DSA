class Solution:
    def vowelOrConsonant(self, ch: str) -> str:
        
        if ch.lower() in ('a','e','i','o','u' ):
            return "Vowel"
        return "Consonant"
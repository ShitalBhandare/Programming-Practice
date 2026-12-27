'''
Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.

Example 1:

Input: ransomNote = "a", magazine = "b"
Output: false

'''

from collections import Counter

def canConstruct(ransomNote: str, magazine: str) -> bool:
    return not (Counter(ransomNote) - Counter(magazine))


'''
Other way


from collections import Counter

def canConstruct(ransomNote: str, magazine: str) -> bool:
    # Early exit if the magazine doesn't have enough total characters
    if len(ransomNote) > len(magazine):
        return False
        
    # Count the frequency of each character in the magazine
    magazine_counts = Counter(magazine)
    
    # Check if we have enough characters for the ransom note
    for char in ransomNote:
        if magazine_counts[char] <= 0:
            return False
        magazine_counts[char] -= 1
        
    return True

'''



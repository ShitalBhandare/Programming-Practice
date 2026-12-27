'''
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

 

Example 1:

Input: s = "anagram", t = "nagaram"

Output: true

Example 2:

Input: s = "rat", t = "car"

Output: false

 
'''

def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    counts = [0] * 26
    for ch_s, ch_t in zip(s, t):
        counts[ord(ch_s) - ord("a")] += 1
        counts[ord(ch_t) - ord("a")] -= 1

    return all(c == 0 for c in counts)

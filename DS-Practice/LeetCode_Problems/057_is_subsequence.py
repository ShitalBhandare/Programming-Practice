'''
Given two strings s and t, return true if s is a subsequence of t, or false otherwise.

A subsequence of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (i.e., "ace" is a subsequence of "abcde" while "aec" is not).

 
'''

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        """
        Determines if string s is a subsequence of string t.
        A subsequence is formed by deleting some (or no) characters 
        from t without changing the relative order of remaining characters.
      
        Args:
            s: The potential subsequence string
            t: The target string to check against
          
        Returns:
            True if s is a subsequence of t, False otherwise
        """
        # Initialize two pointers: one for string s and one for string t
        s_pointer = 0
        t_pointer = 0
      
        # Iterate through both strings simultaneously
        while s_pointer < len(s) and t_pointer < len(t):
            # If characters match, move the s_pointer forward
            if s[s_pointer] == t[t_pointer]:
                s_pointer += 1
            # Always move the t_pointer forward to scan through t
            t_pointer += 1
      
        # If we've matched all characters in s, it's a subsequence
        return s_pointer == len(s)

'''
You are given a string s and an array of strings words. All the strings of words are of the same length.

A concatenated string is a string that exactly contains all the strings of any permutation of words concatenated.

For example, if words = ["ab","cd","ef"], then "abcdef", "abefcd", "cdabef", "cdefab", "efabcd", and "efcdab" are all concatenated strings. "acdbef" is not a concatenated string because it is not the concatenation of any permutation of words.
Return an array of the starting indices of all the concatenated substrings in s. You can return the answer in any order.

 

Example 1:

Input: s = "barfoothefoobarman", words = ["foo","bar"]

Output: [0,9]

Explanation:

The substring starting at 0 is "barfoo". It is the concatenation of ["bar","foo"] which is a permutation of words.
The substring starting at 9 is "foobar". It is the concatenation of ["foo","bar"] which is a permutation of words.


'''

from typing import List
from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        # Count frequency of each word in the words list
        word_count = Counter(words)
      
        # Get lengths: string length, number of words, and length of each word
        string_length = len(s)
        num_words = len(words)
        word_length = len(words[0])  # All words have the same length
      
        result = []
      
        # Try all possible starting positions within a word length
        # This ensures we check all possible alignments
        for start_pos in range(word_length):
            left = right = start_pos
            current_word_count = Counter()
          
            # Slide the window through the string
            while right + word_length <= string_length:
                # Extract the next word from the string
                current_word = s[right:right + word_length]
                right += word_length
              
                # If the word is not in our target words, reset the window
                if word_count[current_word] == 0:
                    left = right
                    current_word_count.clear()
                    continue
              
                # Add the current word to our window
                current_word_count[current_word] += 1
              
                # If we have too many of the current word, shrink window from left
                while current_word_count[current_word] > word_count[current_word]:
                    removed_word = s[left:left + word_length]
                    left += word_length
                    current_word_count[removed_word] -= 1
              
                # Check if we have found a valid concatenation
                # Window size should equal total length of all words
                if right - left == num_words * word_length:
                    result.append(left)
      
        return result

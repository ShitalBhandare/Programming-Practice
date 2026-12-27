'''

Given an integer array nums and an integer k, return true if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k.

 

Example 1:

Input: nums = [1,2,3,1], k = 3
Output: true
Example 2:

Input: nums = [1,0,1,1], k = 1
Output: true
Example 3:

Input: nums = [1,2,3,1,2,3], k = 2
Output: false

'''

from typing import List

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        last_seen = {}
        
        for i, num in enumerate(nums):
            # Check if we've seen this number before and if the distance is <= k
            if num in last_seen and i - last_seen[num] <= k:
                return True
            
            # Update the latest index of the number
            last_seen[num] = i
            
        return False

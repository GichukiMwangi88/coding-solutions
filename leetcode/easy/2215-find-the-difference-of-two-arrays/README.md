# Find the Difference of Two Arrays

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two  **0-indexed**  integer arrays `nums1` and `nums2`, return  *a list*  `answer`  *of size*  `2`  *where:* 

- answer[0] is a list of all distinct integers in nums1 which are not present in nums2.
- answer[1] is a list of all distinct integers in nums2 which are not present in nums1.

 **Note**  that the integers in the lists may be returned in  **any**  order.

 

Original
Python3
 **Example 1:** 

```
Input:nums1 = [1, 2, 3]nums2 = [2, 4, 6]Output: [[1,3],[4,6]]
Explanation:
For nums1, nums1[1] = 2 is present at index 0 of nums2, whereas nums1[0] = 1 and nums1[2] = 3 are not present in nums2. Therefore, answer[0] = [1,3].
For nums2, nums2[0] = 2 is present at index 1 of nums1, whereas nums2[1] = 4 and nums2[2] = 6 are not present in nums1. Therefore, answer[1] = [4,6].
```

 **Example 2:** 

```
Input:nums1 = [1, 2, 3, 3]nums2 = [1, 1, 2, 2]Output: [[3],[]]
Explanation:
For nums1, nums1[2] and nums1[3] are not present in nums2. Since nums1[2] == nums1[3], their value is only included once and answer[0] = [3].
Every integer in nums2 is present in nums1. Therefore, answer[1] = [].

```

 

 **Constraints:** 

- 1 <= nums1.length, nums2.length <= 1000
- -1000 <= nums1[i], nums2[i] <= 1000

## Solution

**Language:** Python  
**Runtime:** 13 ms (beats 22.29%)  
**Memory:** 19.7 MB (beats 9.93%)  
**Submitted:** 2026-11-30T19:17:00.821Z  

```py
class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        # Create a set for nums1 and nums2, that contain distinct elements
        s1 = set(nums1)
        print("Set 1(nums1):", s1)
        s2 = set(nums2)
        print("Set 2(nums2):", s2)

        # Create two lists that contain elements that aren't in either
        # nums1 or nums2
        a = []
        b = []

        # Iterate and check for differences between the two lists
        for num1 in s1:
            if num1 not in s2:
                a.append(num1)
        for num2 in s2:
            if num2 not in s1:
                b.append(num2)

        # Return both lists
        return a, b
        
```

---

[View on LeetCode](https://leetcode.com/problems/find-the-difference-of-two-arrays/)
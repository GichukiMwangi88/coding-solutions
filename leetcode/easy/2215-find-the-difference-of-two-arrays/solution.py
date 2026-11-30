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
        
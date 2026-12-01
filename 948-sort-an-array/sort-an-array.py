
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        # Base case
        if len(nums) <= 1:
            return nums

        # Find middle position
        mid = len(nums) // 2

        # Divide into two parts
        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])

        # Merge both sorted parts
        return self.merge(left, right)

    def merge(self, left, right):

        result = []

        i = 0
        j = 0

        # Compare elements from both lists
        while i < len(left) and j < len(right):

            if left[i] <= right[j]:
                result.append(left[i])
                i += 1

            else:
                result.append(right[j])
                j += 1

        # Add remaining elements
        result.extend(left[i:])
        result.extend(right[j:])

        return result

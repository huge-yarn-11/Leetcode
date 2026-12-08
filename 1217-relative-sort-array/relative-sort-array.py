class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        res = []
        for num in arr2:
            for val in arr1:
                if val == num:
                    res.append(val)
        
        for val in sorted(arr1):
            if val not in arr2:
                res.append(val)
        
        return res
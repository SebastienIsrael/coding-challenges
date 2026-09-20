class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dict_nums = {}
        for index, num in enumerate(nums):
            complement = target - num
            if complement in dict_nums:
                return [dict_nums[complement], index]
            dict_nums[num] = index
            

        
        

        

structure1 = Solution()
nums = [2,7,11,15]
target = 9
answer = structure1.twoSum(nums,target)
print(answer)
nums = [3,2,4]
target = 6
answer = structure1.twoSum(nums,target)
print(answer)
nums = [3,3]
target = 6
answer = structure1.twoSum(nums,target)
print(answer)



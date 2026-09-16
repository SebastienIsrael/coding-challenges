class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dict_nums = {}
        for int_ in nums:
            dict_nums|= {int_: nums.index(int_)}
        

        for key, value in dict_nums.items():
            maybe = target-key
            del dict_nums[key]
            
            if maybe in dict_nums and maybe:
                return [value, dict_nums[maybe]]


structure1 = Solution()
nums = [2,7,11,15]
target = 9
answer = structure1.twoSum(nums,target)
print(answer)
nums = [3,2,4]
target = 6
answer = structure1.twoSum(nums,target)
print(answer)


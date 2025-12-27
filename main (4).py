def majorityElementsec(nums):
         n = len(nums)
         d = {}
         ans = []
         for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]] += 1
            else:
                d[nums[i]] = 1

         for key, value in d.items():
            if value > n // 3:
                ans.append(key)

         return ans
nums = list(map(int, input().split()))
print(majorityElementsec(nums))

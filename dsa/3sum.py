# Given an integer array nums, return all
# the triplets [nums[i], nums[j], nums[k]] 
# such that i != j, i != k, and j != k, and
# nums[i] + nums[j] + nums[k] == 0.

"""logic we have to sort the array and use two pointers
i start from first and ends n-2 beacuse we have right ointer at last
next 2 pointers are left and right 
left starts from i+1 right from n-1 
we chect dub;icates i and i-1 same skip """
try_this_input_example=-1,0,1,2,-1,-4
expected_output=[[[-1,-1,2],[-1,0,1]]]
nums = list(map(int, input("Enter list of numbers: ").split(",")))
res=[]
nums.sort()
n=len(nums)
for i in range(n-2):
    if i>0 and nums[i]==nums[i-1]:
        continue
    left=i+1
    right=n-1
    while left<right:
        t=nums[i]+nums[left]+nums[right]
        if t==0:
            res.append([nums[i],nums[left],nums[right]])
            while left<right and nums[left]==nums[left+1]:
                left+=1
            while left<right and nums[right]==nums[right-1]:
                right-=1
            left+=1
            right-=1
        elif t<0:
            left +=1
        else:
            right-=1
# Check whether triplets exist
if res:
    print("Triplets found:", res)
else:
    print("No triplets found")

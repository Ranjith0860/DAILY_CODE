nums = [2,7,11,15]
target = 9
# Output: [0,1]
has={}
for i ,num in enumerate(nums):  
    # print(i,num)
    if target-num in has:
        print(f'Using hash map optimal\n{[i, has[target - num]]}')
        # print(num,has)
    has[num]=i


# 2:0,1,0
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j]==target:
            print(f'Using brute  \n{[j,i]}')
            
nums.sort()
right=len(nums)-1
left=0
while left< right:
    expect=nums[left]+nums[right]
    if expect== target:
        print(f'Using binary\n{[right,left]}')
        break
    elif expect<target:
        left+=1
    elif expect >target:
        right-=1
print("All Three Approaches")
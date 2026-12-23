#two sum pointer program using python
def two_sum(nums, target):
    seen ={}
    for i, num in enumerate(nums):
        need =target-num
        if need in seen:
            return [seen[need],i]
        seen[num]=i
    return []
print(two_sum([1,2,3,7],9))

# first non repeating characters
def non_repeating_character(value):
    freq={}
    for ch in value:
        freq[ch]=freq.get(value,0)+1
    for ch in value:
        if freq[ch]==1:
            return ch 
    return None
print(non_repeating_character('jeeev'))

#find minimum value

def min_value(nums:list[int])->int:
    min_value=nums[0]
    for num in nums:
        if num<min_value:
            min_value=num
    return min_value
print(min_value([1,3,5,7,0])) 

# find maximum value
def maximum_value(nums:list[int])->int:
    max_value=nums[0]
    for num in nums:
        if num>max_value:
            max_value=num
    return max_value
print(maximum_value([12,3,9,42,50])) 

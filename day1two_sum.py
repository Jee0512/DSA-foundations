#two sum pointer program 
def two_sum_hashmap(nums: list[int], target: int) -> list[int]:
    prev_map = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in prev_map:
            return [prev_map[diff], i]  # Added square brackets for a list
        prev_map[num] = i
    return []  # Fallback if no solution exists

# Test it out!
print(two_sum_hashmap([3, 2, 4], 6))  # Output: [1, 2]

# first non repeating character
def non_repeating_character(value):
    freq={}
    for ch in value:
        freq[ch]=freq.get(value,0)+1
    for ch in value:
        if freq[ch]==1:
            return ch
            
    return None
print(non_repeating_character('jeeev'))

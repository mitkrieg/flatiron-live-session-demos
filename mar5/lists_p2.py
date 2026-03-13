from collections import Counter

    #   0 1 2 3 4 5 6 7 8 9 10 11 12
nums = [1,2,3,4,6,7,8,9,5,4,67, 3, 6,3,4,3,45,3254,23,5425,6346,3456,34,1,1,1,13,3]
text = ["hello","this is a sentence", "my name is mitch", "yayayayay"]
mixture = [1,2,'a',2]
list_of_lists = [
    [1,2,3,4,5],
    ['lets', 'go','fly', 'a', 'kite'],
    mixture
]

# print('Element at postition 3:', nums[3])
# print('Element at postition 10:', nums[10])
# print('Elements between positions 2 and 5:', nums[2:5])
# print('Elements between positions 3 onward', nums[3: ])
# print('Elements before positions 5', nums[ : 5])
# print('Every other element', nums[ : : 2])
# print('Every third element', nums[: : 3])
# print('The last element:', nums[-1])
# print('The third to last element', nums[-3])
# print('Elements from the fith to last to the third to last', nums[-5:-2])
# print('Elements from 4 to 10 reversed', nums[10:4:-1])


# print("xxxxx".join(text))
# nums.append('a')
# print(nums)
# nums.pop()
# print(nums)
# print(nums + text)

# nums[0:5] + nums[6:]

print(Counter(nums))




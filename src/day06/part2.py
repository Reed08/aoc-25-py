import math

arr = []
total = 0

with open("src/day06/input.txt") as f:
    arr = f.readlines()
    nums = []
    for col in range(0, len(arr[0]) - 1).__reversed__():
        num = ""
        for row in range(0, len(arr) - 1):
            num += arr[row][col]
        if num.strip() == "": continue
        nums.append(int(num))
        if arr[len(arr) - 1][col] == "+":
            total += sum(nums)
            nums = []
        elif arr[len(arr) - 1][col] == "*":
            total += math.prod(nums)
            nums = []

print(total)
    
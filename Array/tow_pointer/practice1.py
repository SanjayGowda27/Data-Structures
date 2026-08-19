#Given a sorted array of integers and a target value, find two numbers whose sum is equal to the target.

arr = [1, 2, 3, 4, 6]
target = 6

# Pointer at the beginning of the array
left = 0

# Pointer at the end of the array
right = len(arr) - 1

while left < right:

    # Calculate the sum of the two elements
    total = arr[left] + arr[right]

    # If the sum is equal to target, we found the pair
    if total == target:
        print("Pair:", arr[left], arr[right])
        break

    # If the sum is smaller, move left pointer forward
    elif total < target:
        left += 1

    # If the sum is larger, move right pointer backward
    else:
        right -= 1
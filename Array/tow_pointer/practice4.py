#Given an array containing integers, move all the zeroes to the end of the array while maintaining the relative order of the non-zero elements.

arr = [0, 1, 0, 3, 5, 0, 3, 12]

# slow pointer keeps track of the position
# where the next non-zero element should be placed
slow = 0

# fast pointer goes through every element
for fast in range(len(arr)):

    # Check if the current element is non-zero
    if arr[fast] != 0:

        # Swap the non-zero element with the element
        # at the slow pointer
        arr[slow], arr[fast] = arr[fast], arr[slow]

        # Move slow pointer forward
        slow += 1

print("Array after moving zeroes:", arr)
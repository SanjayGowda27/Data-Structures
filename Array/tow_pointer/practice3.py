# For a sorted array containing duplicate values, remove the duplicates so that every element appears only once.

arr = [1, 1, 2, 2, 3, 4, 4]

# Slow pointer keeps track of the position
# where the next unique element should be placed
slow = 0

# Fast pointer goes through every element
for fast in range(1, len(arr)):

    # Check if the current element is different
    # from the element at the slow pointer
    if arr[fast] != arr[slow]:

        # Move slow pointer forward
        slow += 1

        # Copy the unique element to the slow position
        arr[slow] = arr[fast]

# Elements from index 0 to slow contain unique values
result = arr[:slow + 1]

print("Array after removing duplicates:", result)
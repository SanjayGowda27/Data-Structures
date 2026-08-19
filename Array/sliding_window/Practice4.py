#Find the smallest continuous subarray whose sum is greater than or equal to K.(Variable Size)

arr = [2, 3, 1, 2, 4, 3]
k = 7

left = 0
window_sum = 0

min_length = float('inf')
smallest_window = []

for right in range(len(arr)):

    # Expand the window
    window_sum += arr[right]

    # Shrink the window while sum >= k
    while window_sum >= k:

        # Check if current window is smaller
        if right - left + 1 < min_length:
            min_length = right - left + 1
            smallest_window = arr[left:right + 1]

        # Remove left element
        window_sum -= arr[left]
        left += 1

print("Smallest subarray:", smallest_window)
print("Length:", min_length)
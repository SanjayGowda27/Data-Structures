#Find the maximum average of any k consecutive elements.(Fixed Size)
arr = [1, 12, -5, -6, 50, 3]
k = 4

#Calculate sum of first window
window_sum = sum(arr[:k])

#Store it as maximum sum
max_sum = window_sum

#Slide the window
for i in range(k, len(arr)):

    # Remove the element going out
    window_sum -= arr[i - k]

    # Add the new element coming in
    window_sum += arr[i]

    # Update maximum sum
    max_sum = max(max_sum, window_sum)

#Calculate maximum average
max_avg = max_sum / k

print(max_avg)
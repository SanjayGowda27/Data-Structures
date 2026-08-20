#Coverting the prefix sum array into the orginal array

presum = list(map(int, input("Enter the numbers").split()))
arr = [0]*len(presum)
arr[0] = presum[0]
for i in range(1, len(presum)):
    arr[i] = presum[i] -presum[i-1]
print(arr)


#prefixSum[i] is arr[0] + arr[1] + arr[2] . . . arr[i].
#arr[] = [10, 20, 10, 5, 15]
#prefixSum[0] = 10, 
#prefixSum[1] = 10 + 20 = 30, 
#prefixSum[2] = 10 + 20 + 10 = 40 

arr= list(map(int, input("Enter the numbers").split()))
prefix_sum = [0]*len(arr)
len(prefix_sum)
prefix_sum[0] = arr[0]
prefix_sum[0]
for i in range(1, len(arr)):
    prefix_sum[i] = prefix_sum[i-1]+arr[i]
print(prefix_sum)





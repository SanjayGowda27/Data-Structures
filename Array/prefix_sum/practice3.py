#An Equilibrium Index of an array is an index where:
#Sum of all elements on the left side = Sum of all elements on the right side

arr= list(map(int, input("Enter the numbers").split()))

def findEquilibrium(arr):
    for i in range(len(arr)):
        # Get left sum
        leftSum = sum(arr[:i])

        # Get right sum
        rightSum = sum(arr[i + 1:])

        if leftSum == rightSum:
            return i
            
    return print("Does not have Equilibrium Index")

print(findEquilibrium(arr))
Two Pointer Technique

The Two Pointer Technique is a DSA technique where two pointers are used to traverse an array or string efficiently.

Instead of checking every possible combination using nested loops, two pointers are moved strategically based on the conditions of the problem.

The Two Pointer technique can often reduce the time complexity from O(n²) to O(n).

Types of Two Pointer Technique Practiced
1. Opposite Direction Pointers

One pointer starts from the beginning and the other starts from the end.

left →              ← right
[1, 2, 3, 4, 5, 6]

The pointers move toward each other.

2. Same Direction Pointers

Both pointers move from left to right.

slow →
fast  →
[1, 2, 3, 4, 5]

One pointer can be used to maintain a position while the other searches through the array.

Problems Practiced
1. Two Sum in a Sorted Array

Problem: Given a sorted array and a target value, find two numbers whose sum is equal to the target.

Example:

arr = [1, 2, 3, 4, 6]
target = 6

Output:

2 4
What I Learned
How to initialize left at the beginning and right at the end.
If the current sum is smaller than the target, move left forward.
If the current sum is greater than the target, move right backward.
How a sorted array makes the two-pointer approach possible.
How to solve the problem in O(n) time instead of using nested loops.

Pattern: Opposite Direction Pointers

2. Valid Palindrome

Problem: Check whether a string reads the same from both directions.

Example:

s = "madam"

Output:

True
What I Learned
How to use two pointers from opposite ends of a string.
How to compare characters from both sides.
How to move both pointers toward the center.
How the same two-pointer pattern can be applied to strings.
How to solve the problem in O(n) time with O(1) extra space.

Pattern: Opposite Direction Pointers

3. Remove Duplicates from a Sorted Array

Problem: Given a sorted array containing duplicate values, remove the duplicates so that each element appears only once.

Example:

arr = [1, 1, 2, 2, 3, 4, 4]

Output:

[1, 2, 3, 4]
What I Learned
How to use slow and fast pointers.
How the fast pointer searches through the array.
How the slow pointer keeps track of the position for the next unique element.
How to modify an array in-place.
How to solve the problem in O(n) time with O(1) extra space.

Pattern: Same Direction Pointers

4. Move Zeroes

Problem: Move all zeroes to the end of an array while maintaining the relative order of the non-zero elements.

Example:

arr = [0, 1, 0, 3, 12]

Output:

[1, 3, 12, 0, 0]
What I Learned
How two pointers can move in the same direction.
How the fast pointer searches for non-zero elements.
How the slow pointer maintains the position where the next non-zero element should be placed.
How to modify an array without creating another array.
How to solve the problem in O(n) time with O(1) extra space.

Pattern: Same Direction Pointers

Key Concepts Learned

Through these four problems, I practiced:

Two Pointer technique
Opposite Direction Pointers
Same Direction Pointers
left and right pointers
slow and fast pointers
Working with sorted arrays
Working with strings
In-place array modification
Reducing unnecessary comparisons
Improving time complexity from O(n²) to O(n) in suitable problems
Using O(1) extra space in in-place solutions
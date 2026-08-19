Sliding Window Technique

The Sliding Window technique is used to solve problems involving continuous subarrays or substrings efficiently.

Instead of repeatedly calculating the result for every possible subarray, we maintain a window and move it through the data. This helps reduce unnecessary calculations and often improves the time complexity to O(n).

1. Fixed-Size Sliding Window

In a fixed-size sliding window, the size of the window remains constant (k).

Problems Practiced
1. Maximum Sum of K Consecutive Elements

Problem: Find the maximum sum of k consecutive elements in an array.

Example:

arr = [2, 1, 5, 1, 3, 2]
k = 3

The window moves as:

[2, 1, 5] → 8
[1, 5, 1] → 7
[5, 1, 3] → 9
[1, 3, 2] → 6

Answer: 9

What I Learned
How to create the first window using k elements.
How to remove the element leaving the window.
How to add the new element entering the window.
How to maintain the window sum without recalculating it.
How Sliding Window improves the solution from approximately O(n × k) to O(n).
2. Maximum Average of K Elements

Problem: Find the maximum average of k consecutive elements.

Example:

arr = [1, 12, -5, -6, 50, 3]
k = 4

The maximum sum is:

[12, -5, -6, 50] → 51

Therefore:

Maximum Average = 51 / 4 = 12.75
What I Learned
How the same fixed-size window pattern can be used for different problems.
How maximum average can be found by first finding the maximum window sum.
How to reuse the sliding window instead of recalculating each window.
How to separate the window calculation from the final result calculation.
2. Variable-Size Sliding Window

In a variable-size sliding window, the window size is not fixed.

The window expands and shrinks depending on a specific condition.

Problems Practiced
1. Longest Substring Without Repeating Characters

Problem: Find the longest substring that contains no repeated characters.

Example:

s = "abcabcbb"

The longest substring is:

"abc"
What I Learned
How to use two pointers: left and right.
How to expand the window using the right pointer.
How to shrink the window using the left pointer when a duplicate is found.
How to use a set to keep track of characters currently inside the window.
How to maintain a valid window while searching for the optimal result.
How variable-size windows differ from fixed-size windows.
2. Smallest Subarray With Sum Greater Than or Equal to K

Problem: Find the smallest continuous subarray whose sum is greater than or equal to K.

Example:

arr = [2, 3, 1, 2, 4, 3]
k = 7

The smallest valid subarray is:

[4, 3]

because:

4 + 3 = 7
What I Learned
How to expand the window until a condition is satisfied.
How to shrink the window once the condition becomes valid.
How to find the smallest valid window.
How left and right pointers work together.
How variable-size Sliding Window can be used to find an optimal continuous subarray.
That this particular sum-based approach works directly when the array contains positive numbers.
Key Concepts Learned

Through these four problems, I practiced the following concepts:

Fixed-size Sliding Window
Variable-size Sliding Window
Two-pointer technique using left and right
Expanding a window
Shrinking a window
Maintaining a running sum
Using a set to track unique elements
Working with continuous subarrays and substrings
Avoiding repeated calculations
Improving solutions to O(n) time complexity
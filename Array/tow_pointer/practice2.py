#Given a string, determine whether it is a palindrome.

s = "madam"

# Pointer starting from the beginning
left = 0

# Pointer starting from the end
right = len(s) - 1

is_palindrome = True

while left < right:

    # Compare characters from both ends
    if s[left] != s[right]:

        # If they are different, it is not a palindrome
        is_palindrome = False
        break

    # Move left pointer toward the center
    left += 1

    # Move right pointer toward the center
    right -= 1

print("Palindrome:", is_palindrome)
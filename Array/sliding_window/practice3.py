#Find the Longest substring without repeating characters (Variable Size)
s = "abcabcbbcba"

left = 0
longest = ""
characters = set()

for right in range(len(s)):

    # If duplicate character is found
    while s[right] in characters:
        characters.remove(s[left])
        left += 1

    # Add current character
    characters.add(s[right])

    # Get current substring
    current = s[left:right + 1]

    # Update longest substring
    if len(current) > len(longest):
        longest = current

print(longest)
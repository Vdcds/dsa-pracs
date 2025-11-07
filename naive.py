def naive_string_matching(text, pattern):
    n = len(text)
    m = len(pattern)
    indices = []  # List to store the starting indices of matches
    
    # Traverse the text
    for i in range(n - m + 1):
        # Check if substring matches the pattern
        if text[i:i + m] == pattern:
            indices.append(i)
    
    return indices


# --- Main Program ---
text = input("Enter the text string: ")
pattern = input("Enter the pattern string: ")

# Function call
result = naive_string_matching(text, pattern)

# Display the results
if result:
    print(f"Pattern found at indices: {result}")
else:
    print("No match found.")

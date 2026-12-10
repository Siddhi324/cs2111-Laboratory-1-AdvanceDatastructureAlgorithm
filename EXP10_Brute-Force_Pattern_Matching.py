
# Experiment 10: Brute Force Pattern Matching Algorithm


# Step 1: Brute Force Pattern Matching Function
def bruteForceMatch(text, pattern):

    n = len(text)
    m = len(pattern)

    found = False

    # Check pattern at every possible position
    for i in range(n - m + 1):

        j = 0

        # Compare characters one by one
        while j < m and text[i + j] == pattern[j]:
            j += 1

        # If all characters match
        if j == m:
            print("Pattern found at index", i)
            found = True

    if not found:
        print("Pattern not found in the text.")


# Step 2: Main Function
def main():

    text = input("Enter the text: ")
    pattern = input("Enter the pattern: ")

    # Call pattern matching function
    bruteForceMatch(text, pattern)


# Step 3: Program Execution
if __name__ == "__main__":
    main()

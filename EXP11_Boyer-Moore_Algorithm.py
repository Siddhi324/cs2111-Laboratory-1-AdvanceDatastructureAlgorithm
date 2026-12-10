
# Experiment 11: Boyer-Moore Pattern Matching Algorithm


# Step 1: Build Bad Character Table
def badCharHeuristic(pattern):
    badChar = {}

    for i in range(len(pattern)):
        badChar[pattern[i]] = i

    return badChar


# Step 2: Boyer-Moore Pattern Matching Function
def boyerMooreSearch(text, pattern):

    n = len(text)
    m = len(pattern)

    if m == 0:
        print("Pattern cannot be empty.")
        return

    if m > n:
        print("Pattern not found in the text.")
        return

    # Create bad character table
    badChar = badCharHeuristic(pattern)

    shift = 0
    found = False

    # Search pattern in the text
    while shift <= n - m:

        j = m - 1

        # Compare characters from right to left
        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1

        # If pattern is found
        if j < 0:
            print("Pattern found at index", shift)
            found = True

            # Shift by one to check overlapping matches
            shift += 1

        else:
            # Apply Bad Character Heuristic
            char = text[shift + j]

            shift += max(
                1,
                j - badChar.get(char, -1)
            )

    if not found:
        print("Pattern not found in the text.")


# Step 3: Main Function
def main():

    text = input("Enter the text: ")
    pattern = input("Enter the pattern: ")

    # Call Boyer-Moore search function
    boyerMooreSearch(text, pattern)


# Step 4: Program Execution
if __name__ == "__main__":
    main()

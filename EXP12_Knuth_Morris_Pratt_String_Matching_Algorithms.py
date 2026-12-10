
# Experiment 12: KMP Pattern Matching for Malware Detection


# Step 1: Compute LPS Array
def computeLPS(pattern):

    m = len(pattern)
    lps = [0] * m

    length = 0
    i = 1

    while i < m:

        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1

        else:
            if length != 0:
                length = lps[length - 1]

            else:
                lps[i] = 0
                i += 1

    return lps


# Step 2: KMP Malware Detection Function
def KMPSearch(text, pattern):

    n = len(text)
    m = len(pattern)

    if m == 0:
        print("Malware signature cannot be empty.")
        return

    # Compute LPS array
    lps = computeLPS(pattern)

    i = 0
    j = 0
    found = False

    # Search pattern in text
    while i < n:

        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == m:
            print("Malware signature detected at index", i - j)
            found = True
            j = lps[j - 1]

        elif i < n and text[i] != pattern[j]:

            if j != 0:
                j = lps[j - 1]

            else:
                i += 1

    if not found:
        print("Malware signature not detected.")


# Step 3: Main Function
def main():

    text = input("Enter program code / data stream: ")

    pattern = input("Enter malware signature: ")

    # Call KMP search function
    KMPSearch(text, pattern)


# Step 4: Program Execution
if __name__ == "__main__":
    main()

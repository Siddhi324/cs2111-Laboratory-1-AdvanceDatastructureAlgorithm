
# Experiment 13: Huffman Coding Algorithm for Data Compression

import heapq
from itertools import count

# Unique counter to handle equal frequencies
unique = count()


# Step 1: Define Huffman Tree Node
class Node:

    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None


# Step 2: Build Huffman Tree
def HuffmanCodes(data, freq):

    heap = []

    # Create leaf nodes and insert into Min-Heap
    for i in range(len(data)):
        node = Node(data[i], freq[i])
        heapq.heappush(heap, (node.freq, next(unique), node))

    # Combine nodes with minimum frequencies
    while len(heap) > 1:

        freq1, _, left = heapq.heappop(heap)
        freq2, _, right = heapq.heappop(heap)

        # Create new internal node
        newNode = Node('$', freq1 + freq2)

        newNode.left = left
        newNode.right = right

        heapq.heappush(heap, (newNode.freq, next(unique), newNode))

    # Remaining node becomes root
    root = heap[0][2]

    # Generate Huffman Codes
    printCodes(root)


# Step 3: Print Huffman Codes
def printCodes(root, code=""):

    if root is None:
        return

    # Check leaf node
    if root.left is None and root.right is None:
        print(root.char, ":", code if code else "0")
        return

    # Left branch = 0
    printCodes(root.left, code + "0")

    # Right branch = 1
    printCodes(root.right, code + "1")


# Step 4: Main Function
def main():

    n = int(input("Enter the number of characters: "))

    data = []
    freq = []

    # Accept characters and frequencies
    for i in range(n):

        char = input(f"Enter character {i + 1}: ")
        frequency = int(input(f"Enter frequency of {char}: "))

        data.append(char)
        freq.append(frequency)

    print("\nHuffman Codes:")
    HuffmanCodes(data, freq)


# Step 5: Program Execution
if __name__ == "__main__":
    main()

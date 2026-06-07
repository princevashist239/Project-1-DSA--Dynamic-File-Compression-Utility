# src/node.py

class Node:
    """
    Represents a node in the Huffman Tree.
    """
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        # This allows the heapq module to compare nodes based on frequency
        return self.freq < other.freq
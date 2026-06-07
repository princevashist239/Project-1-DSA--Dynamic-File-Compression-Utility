# src/huffman_core.py
import json
import heapq
from collections import Counter
from src.node import Node

class HuffmanCompressor:
    def __init__(self):
        self.heap = []
        self.codes = {}
        self.reverse_mapping = {}
        
    def save_mapping(self, filepath):
        """Saves the reverse mapping to a JSON file for later decompression."""
        with open(filepath, 'w') as file:
            json.dump(self.reverse_mapping, file)

    def load_mapping(self, filepath):
        """Loads the reverse mapping from a JSON file."""
        with open(filepath, 'r') as file:
            self.reverse_mapping = json.load(file)
    def _calculate_frequency(self, text):
        """Calculates the frequency of each character in the text."""
        return Counter(text)

    def _build_heap(self, frequency):
        """Pushes all characters and their frequencies into a min-heap."""
        for key in frequency:
            node = Node(key, frequency[key])
            heapq.heappush(self.heap, node)

    def _build_tree(self):
        """Builds the Huffman tree by merging nodes with the lowest frequencies."""
        while len(self.heap) > 1:
            node1 = heapq.heappop(self.heap)
            node2 = heapq.heappop(self.heap)
            
            merged = Node(None, node1.freq + node2.freq)
            merged.left = node1
            merged.right = node2
            
            heapq.heappush(self.heap, merged)

    def _generate_codes_helper(self, root, current_code):
        """Recursively traverses the tree to assign binary codes."""
        if root is None:
            return
        
        if root.char is not None:
            self.codes[root.char] = current_code
            self.reverse_mapping[current_code] = root.char
            return
            
        self._generate_codes_helper(root.left, current_code + "0")
        self._generate_codes_helper(root.right, current_code + "1")

    def compress(self, text):
        """Main method to compress text into a binary string."""
        if not text:
            return ""
            
        frequency = self._calculate_frequency(text)
        self._build_heap(frequency)
        self._build_tree()
        
        # Extract the root of the tree and generate codes
        root = heapq.heappop(self.heap)
        self._generate_codes_helper(root, "")
        
        # Replace characters with their binary codes
        encoded_text = "".join([self.codes[char] for char in text])
        return encoded_text

    def decompress(self, encoded_text):
        """Main method to decompress a binary string back to text."""
        current_code = ""
        decoded_text = ""
        
        for bit in encoded_text:
            current_code += bit
            if current_code in self.reverse_mapping:
                character = self.reverse_mapping[current_code]
                decoded_text += character
                current_code = ""
                
        return decoded_text
    

    @staticmethod
    def calculate_ratio(original_text, compressed_binary):
        """Calculates the compression ratio."""
        orig_size = len(original_text) * 8  # Assuming 8 bits per character
        comp_size = len(compressed_binary)
        return orig_size / comp_size if comp_size > 0 else 0
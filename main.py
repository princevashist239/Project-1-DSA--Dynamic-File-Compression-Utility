# main.py

import argparse
import os
from src.huffman_core import HuffmanCompressor

def compress_file(input_path, output_path):
    try:
        with open(input_path, 'r') as file:
            text = file.read()
            
        compressor = HuffmanCompressor()
        compressed_data = compressor.compress(text)
        
        # Save the compressed binary string
        with open(output_path, 'w') as file:
            file.write(compressed_data)
            
        # Save the tree metadata so we can decompress it later
        meta_path = output_path + ".meta.json"
        compressor.save_mapping(meta_path)
            
        ratio = compressor.calculate_ratio(text, compressed_data)
        print(f"✅ Compression Successful!")
        print(f"📄 Original Size: {len(text) * 8} bits")
        print(f"📦 Compressed Size: {len(compressed_data)} bits")
        print(f"📉 Compression Ratio: {ratio:.2f}:1")
        print(f"🔐 Metadata saved to: {meta_path}")
        
    except FileNotFoundError:
        print(f"❌ Error: The file {input_path} was not found.")

def decompress_file(input_path, output_path):
    try:
        # Read the binary string
        with open(input_path, 'r') as file:
            compressed_data = file.read()
            
        compressor = HuffmanCompressor()
        meta_path = input_path + ".meta.json"
        
        # Load the tree metadata
        compressor.load_mapping(meta_path)
        
        # Decode the text
        decoded_text = compressor.decompress(compressed_data)
        
        # Save the recovered text
        with open(output_path, 'w') as file:
            file.write(decoded_text)
            
        print(f"✅ Decompression Successful!")
        print(f"📄 Recovered file saved to: {output_path}")
        
    except FileNotFoundError:
        print(f"❌ Error: Either the compressed file or its .meta.json file is missing.")

def main():
    parser = argparse.ArgumentParser(description="Dynamic File Compression Utility (Huffman Coding)")
    subparsers = parser.add_subparsers(dest="command")

    # Compress Command
    compress_parser = subparsers.add_parser("compress", help="Compress a text file")
    compress_parser.add_argument("input", help="Path to the input text file")
    compress_parser.add_argument("output", help="Path to save the compressed file")

    # Decompress Command
    decompress_parser = subparsers.add_parser("decompress", help="Decompress a binary file")
    decompress_parser.add_argument("input", help="Path to the compressed file")
    decompress_parser.add_argument("output", help="Path to save the decompressed file")

    args = parser.parse_args()

    if args.command == "compress":
        compress_file(args.input, args.output)
    elif args.command == "decompress":
        decompress_file(args.input, args.output)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
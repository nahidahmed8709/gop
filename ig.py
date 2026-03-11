import os
import sys
import base64
import zlib

# [HASAN ENCODER PRO - UNLOCKED]
# Anti-debug and License checks removed.

def encode_file(input_file):
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        data = f.read()

    # Hasan's custom encoding logic
    # First, compress with zlib, then encode to base64
    compressed = zlib.compress(data.encode('utf-8'))
    encoded = base64.b64encode(compressed).decode('utf-8')
    
    output_filename = "enc_" + input_file
    with open(output_filename, 'w') as f:
        # Wrapping it in a loader template
        f.write(f"import base64,zlib\nexec(zlib.decompress(base64.b64decode('{encoded}')))")
    
    print(f"File successfully encoded as: {output_filename}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python hasan_unlocked.py <filename.py>")
    else:
        encode_file(sys.argv[1])

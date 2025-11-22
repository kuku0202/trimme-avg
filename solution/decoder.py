import sys
import base64

def decode_stream(input_stream):
    """
    Reads an ASCII input stream line-by-line, cleans it, and yields 
    decoded binary chunks.
    """
    for line in input_stream:
        line = line.strip()
        if line.startswith('#'):
            continue
        clean_line = "".join(char for char in line if not char.isspace())
        if not clean_line:
            continue
        padding_needed = len(clean_line) % 4
        if padding_needed:
            clean_line += '=' * (4 - padding_needed)
        try:
            decoded_bytes = base64.b64decode(clean_line)
            if decoded_bytes:
                yield decoded_bytes
        except Exception as error:
            sys.stderr.write(f"Warning: Base64 decode failed: {error}\n")
            raise error

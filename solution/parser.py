import struct

# Command Opcodes
RESET = 0x00        
SLAT = 0x01        
SUAT = 0x02        
SLPT = 0x03        
SUPT = 0x04        
SWS = 0x05         
NEW_SAMPLES = 0x10  

class StreamParser:
    """
    Parses a stream of binary chunks into a sequence of commands.
    """
    def __init__(self, byte_chunk_iterator):
        self.byte_iterator = byte_chunk_iterator
        self.buffer = bytearray()
        self.buffer_offset = 0

    def _ensure_buffer_has(self, required_bytes):
        """
        Tries to make sure we have at least 'required_bytes' available 
        in the buffer starting from current offset.
        """
        while len(self.buffer) - self.buffer_offset < required_bytes:
            try:
                chunk = next(self.byte_iterator)
                self.buffer.extend(chunk)
            except StopIteration:
                return False
        return True

    def _read_bytes(self, count):
        """
        Consumes 'count' bytes from the buffer and advances the offset.
        """
        data = self.buffer[self.buffer_offset : self.buffer_offset + count]
        self.buffer_offset += count
        if self.buffer_offset > 65536: # 64KB
            self.buffer = self.buffer[self.buffer_offset:]
            self.buffer_offset = 0
        return data

    def parse(self):
        """
        Generator that yields (command_code, value) tuples.
        """
        while self._ensure_buffer_has(1):
            opcode = self._read_bytes(1)[0]
            if opcode == RESET:
                yield (RESET, None)
            elif opcode == SLAT:
                if not self._ensure_buffer_has(1): break
                value = self._read_bytes(1)[0]
                yield (SLAT, value)
            elif opcode == SUAT:
                if not self._ensure_buffer_has(1): break
                value = self._read_bytes(1)[0]
                yield (SUAT, value)
            elif opcode == SLPT:
                if not self._ensure_buffer_has(1): break
                value = self._read_bytes(1)[0]
                yield (SLPT, value)
            elif opcode == SUPT:
                if not self._ensure_buffer_has(1): break
                value = self._read_bytes(1)[0]
                yield (SUPT, value)
            elif opcode == SWS:
                if not self._ensure_buffer_has(4): break
                raw_bytes = self._read_bytes(4)
                value = struct.unpack('>I', raw_bytes)[0]
                yield (SWS, value)
            elif opcode == NEW_SAMPLES:
                if not self._ensure_buffer_has(1): break
                count = self._read_bytes(1)[0]
                bytes_needed = count * 8
                if not self._ensure_buffer_has(bytes_needed): break
                raw_floats = self._read_bytes(bytes_needed)
                unpack_format = '>' + ('d' * count)
                samples = struct.unpack(unpack_format, raw_floats)
                yield (NEW_SAMPLES, samples)
            else:
                pass

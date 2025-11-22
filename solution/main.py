import sys
from .decoder import decode_stream
from .parser import StreamParser
from .calculator import TrimmedAverageCalculator

def main():
    """
    Entry point for the Online Trimmed Average Calculator.
    """
    calculator = TrimmedAverageCalculator()
    byte_stream = decode_stream(sys.stdin)
    parser = StreamParser(byte_stream)
    for command, value in parser.parse():
        output_lines = calculator.process_command(command, value)
        for result_line in output_lines:
            sys.stdout.write(result_line + '\n')
if __name__ == "__main__":
    main()

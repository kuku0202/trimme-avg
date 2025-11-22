# Online Trimmed Average Calculator

## Overview

This program calculates an online, moving, trimmed average of a stream of numerical data. It decodes a custom binary input format delivered via Base64-encoded text lines, parses instructions to configure window size and trimming parameters, and outputs the calculated average for each window.

## Design & Implementation

The solution is architected as a streaming pipeline with three main components:

1.  **Decoder (`decoder.py`)**: Reads ASCII input and decodes Base64 into a binary byte stream.
2.  **Parser (`parser.py`)**: Parses opcodes and arguments according to the specification, and yields outputs for calculator.
3.  **Calculator (`calculator.py`)**: Computes the averages.

## Usage

To run the program with input from a file:

```bash
python -m solution.main < inputs/example-1.txt
```

## Context, Considerations, and Design Notes

### Design Decisions & Trade-offs

*   **Decision**: Using Treap as data structure.
*   **Trade-off**: Debugging can be slightly harder than batch processing since the state is transient, but it is fast algorithm.


## Files

-   `solution/main.py`: Execute point.
-   `solution/decoder.py`: Base64 stream decoding.
-   `solution/parser.py`: Binary instruction parsing.
-   `solution/calculator.py`: Business logic for moving average.
-   `solution/treap.py`: Custom Treap implementation

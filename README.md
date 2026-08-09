# BTX50 Cancer Indicator Scanner

Python script that scans a free-text file for the cancer indicator **BTX50** and checks whether the word **intense** appears within the five words immediately before or after each occurrence.

## Features

- Case-insensitive search for `BTX50`
- Configurable window size (default ±5 words)
- Counts total BTX50 occurrences and those that co-occur with "intense"
- Optional verbose mode that prints the surrounding context of every match

## Requirements

- Python 3.8+

## Usage

```bash
python btx50_scanner.py path/to/your/textfile.txt
```

### Options

```
-w, --window N    Number of words to examine before/after BTX50 (default: 5)
-v, --verbose     Print the context of every BTX50 occurrence
```

### Example

```bash
python btx50_scanner.py sample_report.txt -v
```

Output:

```
============================================================
BTX50 Cancer Indicator Scan Summary
============================================================
File analysed          : sample_report.txt
Window size            : ±5 words
Total BTX50 occurrences: 3
BTX50 near 'intense'   : 1
============================================================
```

## How it works

1. The file is read and tokenised into words (alphanumeric sequences).
2. Every occurrence of the token `BTX50` (any capitalisation) is located.
3. For each occurrence the five preceding and five following words are examined.
4. If the word `intense` appears anywhere in that window the occurrence is counted as a positive match.
5. A concise summary is printed.

## License

MIT

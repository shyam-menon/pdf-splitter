# PDF Splitter Application

A comprehensive PDF splitting application with both GUI and command-line interfaces. Split PDF files into individual pages, chunks, or custom page ranges.

## Features

- **Multiple splitting methods:**
  - Split into individual pages
  - Split into chunks of N pages
  - Split by custom page ranges
- **Two interfaces:**
  - User-friendly GUI application
  - Command-line interface for automation
- **Flexible output options:**
  - Choose output directory
  - Automatic file naming
- **Error handling and validation**

## Installation

1. **Prerequisites:**
   - Python 3.6 or higher
   - pip package manager

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install PyPDF2
   ```

## Usage

### GUI Application

Run the graphical interface:

```bash
python pdf_splitter.py
```

**GUI Features:**
- Browse and select PDF files
- Choose splitting method with radio buttons
- Visual progress indicator
- Error messages and success notifications
- Output directory selection

**Splitting Methods in GUI:**
1. **Split by page ranges:** Enter ranges like `1-5, 7-10, 15`
2. **Split into individual pages:** Creates one file per page
3. **Split into chunks:** Specify pages per chunk

### Command Line Interface

Run the CLI version:

```bash
python pdf_splitter_cli.py [options] input.pdf
```

**CLI Examples:**

```bash
# Get PDF information
python pdf_splitter_cli.py document.pdf --info

# Split into individual pages
python pdf_splitter_cli.py document.pdf --individual

# Split into chunks of 5 pages each
python pdf_splitter_cli.py document.pdf --chunks 5

# Split by specific page ranges
python pdf_splitter_cli.py document.pdf --ranges "1-5,10-15,20"

# Specify output directory
python pdf_splitter_cli.py document.pdf --individual --output ./split_files/
```

**CLI Options:**
- `--individual`: Split into individual pages
- `--chunks N`: Split into chunks of N pages
- `--ranges "x-y,z"`: Split by page ranges
- `--output DIR`: Specify output directory
- `--info`: Show PDF information only
- `--help`: Show help message

## Output File Naming

The application automatically names output files based on the splitting method:

- **Individual pages:** `filename_page_1.pdf`, `filename_page_2.pdf`, etc.
- **Chunks:** `filename_chunk_1_pages_1-5.pdf`, `filename_chunk_2_pages_6-10.pdf`, etc.
- **Page ranges:** `filename_pages_1-5.pdf`, `filename_page_10.pdf`, etc.

## Page Range Syntax

When specifying page ranges (GUI or CLI), use this format:
- Single page: `5`
- Page range: `1-10`
- Multiple ranges: `1-5,8-12,15`
- Mixed: `1-3,7,10-15,20`

**Note:** Page numbers are 1-based (first page is page 1).

## Error Handling

The application handles various error conditions:
- Invalid PDF files
- Invalid page ranges
- File permission issues
- Missing input files
- Invalid command-line arguments

## File Structure

```
PDF split/
├── pdf_splitter.py          # GUI application
├── pdf_splitter_cli.py      # Command-line interface
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Examples

### Example 1: Split a 20-page document into individual pages
```bash
python pdf_splitter_cli.py report.pdf --individual
```
Creates: `report_page_1.pdf`, `report_page_2.pdf`, ..., `report_page_20.pdf`

### Example 2: Split into chapters (chunks of 5 pages)
```bash
python pdf_splitter_cli.py book.pdf --chunks 5
```
Creates: `book_chunk_1_pages_1-5.pdf`, `book_chunk_2_pages_6-10.pdf`, etc.

### Example 3: Extract specific sections
```bash
python pdf_splitter_cli.py manual.pdf --ranges "1-3,10-15,25-30"
```
Creates: `manual_pages_1-3.pdf`, `manual_pages_10-15.pdf`, `manual_pages_25-30.pdf`

## Troubleshooting

### Common Issues:

1. **"No module named 'PyPDF2'"**
   - Solution: Install PyPDF2 with `pip install PyPDF2`

2. **"Permission denied" error**
   - Solution: Ensure you have write permissions to the output directory

3. **"Invalid page range" error**
   - Solution: Check that page numbers exist in the PDF and use correct format

4. **GUI doesn't start**
   - Solution: Ensure tkinter is installed (usually included with Python)

### Getting Help:

- Use `python pdf_splitter_cli.py --help` for CLI help
- Check PDF info with `python pdf_splitter_cli.py yourfile.pdf --info`

## Requirements

- Python 3.6+
- PyPDF2 library
- tkinter (for GUI, usually included with Python)

## License

This project is open source and available under the MIT License.

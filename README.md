# pdf2txt

Extract Arabic words from a text-based PDF and reshape them so the output reads in the correct direction.

PyPDF2 returns Arabic in logical order. `arabic-reshaper` rebuilds the letter forms, and `python-bidi` sets the display direction. Bring your own PDF. This repository does not include a sample document.

## Features

- Reads a text-based PDF with PyPDF2
- Keeps Arabic characters and drops the rest
- Reshapes and reorders the text for display
- Writes a UTF-8 text file

## Tech stack

- Python 3
- PyPDF2
- arabic-reshaper
- python-bidi

## Screenshot

<!-- Run the tool on a short Arabic PDF you wrote, then save the crop here. -->

![Arabic text written to the output file](docs/arabic-output.png)

## Installation

```bash
git clone https://github.com/shokriw/pdf2txt.git
cd pdf2txt
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate with `.venv\\Scripts\\activate`.

## Usage

```bash
python main.py path/to/your-file.pdf -o output.txt
```

The script prints a one-line confirmation and writes `output.txt`. It does not OCR scanned pages, and it does not keep Latin text.

## What this solves

Arabic extracted from a PDF is often a string of isolated letters in the wrong visual order. Reshaping and bidi correction make the extract readable before it is pasted into another tool.

## What I learned

Extraction and display are separate steps. Getting the characters out is not enough when the script also has to undo letter-form and direction problems. The source PDF stays off the repository.

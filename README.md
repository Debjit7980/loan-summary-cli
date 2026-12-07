# Loan Summary CLI

A Python command-line application that reads loan records from a CSV file, validates the data, and generates a summary of loan amounts by status in Indian Rupees (INR).

## Features

- Read loan records from CSV files.
- Validate input data using Pydantic.
- Use dataclasses to structure loan records and summaries.
- Calculate total loan amounts and status-wise breakdowns.
- Format currency using the Indian numbering system.
- Accept custom CSV file paths through command-line arguments.
- Log application activity and validation errors.

## Project Structure

```text
loan-summary-cli/
├── data/
│   └── loans.csv
├── logs/
│   └── app.log
├── main.py
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.12+
- Pydantic 2.x

## Installation

Clone the repository:

```bash
git https://github.com/Debjit7980/loan-summary-cli.git
cd loan-summary-cli
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run using the default CSV file:

```bash
python main.py
```

Specify a custom CSV file:

```bash
python main.py --file data/loans.csv
```

View available command-line options:

```bash
python main.py --help
```

## Sample Output

```text
========== LOAN SUMMARY ==========
Total Records : 5
Total Amount  : ₹2,55,000.00

---------- STATUS BREAKDOWN ----------
Approved : 3 loans | ₹1,85,000.00
Pending  : 1 loans | ₹30,000.00
Rejected : 1 loans | ₹40,000.00
```

## Technologies Used

- Python
- CSV
- Pydantic
- Dataclasses
- Logging
- Argparse
- Decimal


# import csv
# from pathlib import Path

# ===============================================================================================================
#importing database connections and loading the records in the list to summarize the loans later in the program.
from database import read_loan_records_from_db
# ===============================================================================================================

from models import LoanRecord, LoanSummary
import logging
import argparse
from decimal import Decimal

APP_VERSION = "1.0.0"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/app.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


# ========================================================================================
# Reading the loan records from the CSV file and adding them to the list after validation
# ========================================================================================

# def read_loan_records(file_path: Path) -> list[LoanRecord]:
#     """Read, validate and convert loan records."""

#     records = []

#     with file_path.open(
#         mode="r",
#         newline="",
#         encoding="utf-8"
#     ) as file:

#         reader = csv.DictReader(file)

#         for row in reader:
#             try:
#                 # Validate incoming CSV data
#                 validated_loan = LoanInput.model_validate(row)

#                 # Convert validated data into a dataclass object
#                 loan = LoanRecord(
#                     loan_id=validated_loan.loan_id,
#                     customer_name=validated_loan.customer_name,
#                     loan_amount_inr=validated_loan.loan_amount_inr,
#                     status=validated_loan.status,
#                     issue_date=validated_loan.issue_date
#                 )

#                 records.append(loan)

#             except ValidationError as error:
#                 logger.warning(
#                     "Invalid loan record %s: %s",
#                     row.get("loan_id", "Unknown"),
#                     error.errors()
#                 )

#                 continue

#     return records


#Function to calculate Loan Summary from the CSV
def calculate_summary(loans: list[LoanRecord]) -> LoanSummary:
    """Calculate loan totals grouped by status."""

    total_amount = Decimal("0")

    approved_count = 0
    approved_amount = Decimal("0")

    pending_count = 0
    pending_amount = Decimal("0")

    rejected_count = 0
    rejected_amount = Decimal("0")

    for loan in loans:
        total_amount += loan.loan_amount_inr

        if loan.status == "Approved":
            approved_count += 1
            approved_amount += loan.loan_amount_inr

        elif loan.status == "Pending":
            pending_count += 1
            pending_amount += loan.loan_amount_inr

        elif loan.status == "Rejected":
            rejected_count += 1
            rejected_amount += loan.loan_amount_inr

    return LoanSummary(
        total_records=len(loans),
        total_amount=total_amount,
        approved_count=approved_count,
        approved_amount=approved_amount,
        pending_count=pending_count,
        pending_amount=pending_amount,
        rejected_count=rejected_count,
        rejected_amount=rejected_amount
    )
def format_inr(amount: Decimal) -> str:
    amount_str = f"{amount:.2f}"
    integer_part, decimal_part = amount_str.split(".")

    if len(integer_part) > 3:
        last_three = integer_part[-3:]
        remaining = integer_part[:-3]

        groups = []

        while remaining:
            groups.insert(0, remaining[-2:])
            remaining = remaining[:-2]

        integer_part = ",".join(groups + [last_three])

    return f"₹{integer_part}.{decimal_part}"


#Display the Summary with proper formatting
def display_summary(summary: LoanSummary):
    """Display loan summary in a readable INR format."""

    print("\n========== LOAN SUMMARY ==========")

    print(f"Total Records : {summary.total_records}")
    print(f"Total Amount  : {format_inr(summary.total_amount)}")

    print("\n---------- STATUS BREAKDOWN ----------")
    print(f"Approved : {summary.approved_count} loans | {format_inr(summary.approved_amount)}")
    print(f"Pending  : {summary.pending_count} loans | {format_inr(summary.pending_amount)}")
    print(f"Rejected : {summary.rejected_count} loans | {format_inr(summary.rejected_amount)}")

    print("=" * 38)


def parse_arguments():
    parser = argparse.ArgumentParser(
        # description="Loan Summary CLI - Analyse loan records from a CSV file"
        description="Loan Summary CLI - Analyse loan records from a PostgreSQL"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"Loan Summary CLI v{APP_VERSION}"
    )

    # parser.add_argument(
    #     "--file",
    #     type=Path,
    #     default=Path("data/loans.csv"),
    #     help="Path to the loan CSV file"
    # )

    return parser.parse_args()

def main():
    parse_arguments()

    logger.info("Starting Loan Summary CLI")
    logger.info("Connecting to PostgreSQL database")

    try:
        loans = read_loan_records_from_db()

        logger.info("Retrieved %d loan records", len(loans))

        summary = calculate_summary(loans)
        display_summary(summary)

        logger.info(
            "Successfully processed %d loan records",
            len(loans)
        )

        print("\n========== LOAN RECORDS ==========")
        for loan in loans:
            print(loan)

    except Exception:
        logger.exception("Failed to process loan records")


if __name__ == "__main__":
    main()



# def main():
#     args = parse_arguments()
#     csv_file = args.file
#     if not csv_file.exists():
#         logger.error("CSV file not found: %s", csv_file)
#         return

#     logger.info("Starting Loan Summary CLI")
#     logger.info("Reading CSV file: %s", csv_file)

#     loans = read_loan_records(csv_file)
#     summary = calculate_summary(loans)
#     display_summary(summary)

#     logger.info("Successfully processed %d loan records", len(loans))

#     print("\n========== LOAN RECORDS ==========")
#     for loan in loans:
#         print(loan)


# if __name__ == "__main__":
#     main()
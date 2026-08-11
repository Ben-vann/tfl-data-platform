import json
import logging
import sys
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)

EXPECTED_LINE_COUNT = 11


def validate_data(raw_data):
    """Validate the structure and contents of TfL line status data."""

    # Check required top-level fields
    required_top_level_fields = [
        "extracted_at",
        "source",
        "data",
    ]

    for field in required_top_level_fields:
        if field not in raw_data:
            raise ValueError(
                f"Missing top-level field: {field}"
            )

    data = raw_data["data"]

    # Check number of lines
    if len(data) != EXPECTED_LINE_COUNT:
        raise ValueError(
            f"Expected {EXPECTED_LINE_COUNT} lines, "
            f"but received {len(data)}."
        )

    # Check required fields for each line
    required_line_fields = [
        "id",
        "name",
        "lineStatuses",
    ]

    for line in data:
        missing_fields = [
            field
            for field in required_line_fields
            if field not in line
        ]

        if missing_fields:
            raise ValueError(
                f"Line {line.get('name', 'UNKNOWN')} "
                f"is missing fields: {missing_fields}"
            )

    # Check for duplicate line IDs
    line_ids = [line["id"] for line in data]

    if len(line_ids) != len(set(line_ids)):
        raise ValueError(
            "Duplicate line IDs detected."
        )

    return True


def main():
    raw_dir = Path("data/raw")

    files = sorted(
        raw_dir.glob("line_status_*.json")
    )

    if not files:
        logger.error("No raw data files found.")
        sys.exit(1)

    latest_file = files[-1]

    with open(
        latest_file,
        "r",
        encoding="utf-8",
    ) as f:
        raw_data = json.load(f)

    logger.info(
        "Validating: %s",
        latest_file,
    )

    try:
        validate_data(raw_data)

        logger.info(
            "Expected lines: %s",
            EXPECTED_LINE_COUNT,
        )

        logger.info(
            "Received lines: %s",
            len(raw_data["data"]),
        )

        logger.info(
            "Duplicate line IDs: 0"
        )

        logger.info(
            "Data quality checks passed."
        )

    except ValueError as error:
        logger.error("%s", error)
        sys.exit(1)


if __name__ == "__main__":
    main()
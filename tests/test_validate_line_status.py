import pytest

from src.validate_line_status import validate_data


def make_valid_data():
    return {
        "extracted_at": "2026-08-11T11:30:00",
        "source": "https://api.tfl.gov.uk/Line/Mode/tube/Status",
        "data": [
            {
                "id": f"line-{i}",
                "name": f"Line {i}",
                "lineStatuses": [
                    {
                        "statusSeverity": 10,
                        "statusSeverityDescription": "Good Service",
                    }
                ],
            }
            for i in range(11)
        ],
    }


def test_valid_data_passes():
    data = make_valid_data()

    assert validate_data(data) is True


def test_wrong_number_of_lines_fails():
    data = make_valid_data()

    data["data"].pop()

    with pytest.raises(ValueError, match="Expected 11 lines"):
        validate_data(data)
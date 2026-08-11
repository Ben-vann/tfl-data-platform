import pandas as pd


def test_tfl_json_transforms_to_expected_records():
    # Arrange
    raw_data = {
        "extracted_at": "2026-08-11T10:30:00",
        "data": [
            {
                "id": "bakerloo",
                "name": "Bakerloo",
                "lineStatuses": [
                    {
                        "statusSeverity": 10,
                        "statusSeverityDescription": "Good Service",
                    }
                ],
            },
            {
                "id": "central",
                "name": "Central",
                "lineStatuses": [
                    {
                        "statusSeverity": 9,
                        "statusSeverityDescription": "Minor Delays",
                        "reason": "Train cancellations",
                    }
                ],
            },
        ],
    }

    # Act
    records = []

    for line in raw_data["data"]:
        status = line["lineStatuses"][0]

        records.append(
            {
                "captured_at": raw_data["extracted_at"],
                "line_id": line["id"],
                "line_name": line["name"],
                "status_code": status["statusSeverity"],
                "status_description": status["statusSeverityDescription"],
                "reason": status.get("reason"),
            }
        )

    df = pd.DataFrame(records)

    df["captured_at"] = pd.to_datetime(df["captured_at"])

    # Assert
    assert len(df) == 2
    assert list(df["line_id"]) == ["bakerloo", "central"]
    assert list(df["line_name"]) == ["Bakerloo", "Central"]
    assert list(df["status_code"]) == [10, 9]
    assert list(df["status_description"]) == [
        "Good Service",
        "Minor Delays",
    ]
    assert pd.isna(df.loc[0, "reason"])
    assert df.loc[1, "reason"] == "Train cancellations"
    assert pd.api.types.is_datetime64_any_dtype(df["captured_at"])
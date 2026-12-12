from datetime import date, timedelta

import pytest
from pydantic import ValidationError

from fde_practice.models import Sample


@pytest.mark.parametrize(
    "field, sample_id, patient_id, sample_type, collected_on, status," +
    "concentration_ng_ul",
    [
        ("sample_id", "S-1", "patient_67", "tumor", "2016-11-13", "sequenced", 0.15),
        ("patient_id", "S-1234", "", "tumor", "2016-11-13", "sequenced", 0.15),
        (
            "sample_type",
            "S-1234",
            "patient_67",
            "lung",
            "2016-11-13",
            "sequenced",
            0.15,
        ),
        (
            "collected_on",
            "S-1234",
            "patient_67",
            "tumor",
            date.today() + timedelta(days=1),
            "sequenced",
            0.15,
        ),
        ("status", "S-1234", "patient_67", "tumor", "2016-11-13", "queued", 0.15),
        (
            "concentration_ng_ul",
            "S-1234",
            "patient_67",
            "tumor",
            "2016-11-13",
            "sequenced",
            -0.15,
        ),
    ],
)
def test_invalid_sample(
    field: str,
    sample_id: str,
    patient_id: str,
    sample_type: str,
    collected_on: str | date,
    status: str,
    concentration_ng_ul: float,
) -> None:
    with pytest.raises(ValidationError) as exc_info:
        Sample.model_validate(
            {
                "sample_id": sample_id,
                "patient_id": patient_id,
                "sample_type": sample_type,
                "collected_on": collected_on,
                "status": status,
                "concentration_ng_ul": concentration_ng_ul,
            }
        )

    errors = exc_info.value.errors()
    assert len(errors) == 1
    assert errors[0]["loc"] == (field,)


def test_valid_sample() -> None:
    sample = Sample.model_validate(
        {
            "sample_id": "S-0001",
            "patient_id": "  P1  ",
            "sample_type": "blood",
            "collected_on": "2026-01-15",
        }
    )

    assert sample.sample_id == "S-0001"
    assert sample.patient_id == "P1"
    assert sample.status == "received"
    assert sample.concentration_ng_ul is None

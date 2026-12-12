from datetime import date
from enum import StrEnum
from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints, field_validator


class Status(StrEnum):
    RECEIVED = "received"
    SEQUENCED = "sequenced"
    FAILED = "failed"


class SampleType(StrEnum):
    BLOOD = "blood"
    TUMOR = "tumor"
    BONE_MARROW = "bone_marrow"


class Sample(BaseModel):
    sample_id: str = Field(pattern=r"^S-\d{4}$")
    patient_id: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    sample_type: SampleType
    collected_on: date
    status: Status = Status.RECEIVED
    concentration_ng_ul: float | None = Field(default=None, gt=0)

    @field_validator("collected_on")
    @classmethod
    def not_in_future(cls, v: date) -> date:
        if v > date.today():
            raise ValueError("collected_on cannot be in the future")
        return v

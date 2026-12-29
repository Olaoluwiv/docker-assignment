from pydantic import BaseModel, Field, field_validator


class CalculationRequest(BaseModel):
    first_name: str = Field(min_length=1, max_length=100)
    second_name: str = Field(min_length=1, max_length=100)

    @field_validator("first_name", "second_name")
    @classmethod
    def validate_name(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Name cannot be empty or contain only spaces.")

        return value


class CalculationResponse(BaseModel):
    id: int
    first_name: str
    second_name: str
    compatibility_score: int
    message: str

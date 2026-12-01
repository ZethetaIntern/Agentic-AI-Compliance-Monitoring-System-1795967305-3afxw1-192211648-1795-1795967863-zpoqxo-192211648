from pydantic import BaseModel, ConfigDict, Field


class CommunicationAnalysis(BaseModel):
    model_config = ConfigDict(extra="forbid")
    indicator_found: bool
    summary: str = Field(min_length=1, max_length=2000)
    explanation: str = Field(min_length=1, max_length=4000)
    evidence_ids: list[str] = Field(min_length=1, max_length=100)

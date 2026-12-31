
from typing import Literal

from pydantic import BaseModel, Field


class ProjectIdea(BaseModel):
    """Schema for one programming project suggestion."""

    name: str = Field(
        description="A short, meaningful project name."
    )

    difficulty: Literal[
        "Beginner", "Intermediate", "Advanced"
    ] = Field(
        description="The project's difficulty level."
    )

    duration_days: int = Field(
        gt=0,
        le=365,
        description="Estimated duration in days, from 1 to 365."
    )

    description: str = Field(
        min_length=10,
        description="A useful description of the project."
    )


class ProjectIdeas(BaseModel):
    """Schema containing multiple project suggestions."""

    projects: list[ProjectIdea] = Field(
        min_length=1,
        max_length=3,
        description="Between one and three project ideas."
    )

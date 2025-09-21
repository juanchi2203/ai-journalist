from typing import Optional, Dict, List
from pydantic import BaseModel, Field, field_validator
import re

class EditorialeSchema(BaseModel):
    title: str = Field(description="A shrewd title in markdown format (# heading 1)")
    impact_hook: str = Field(description="A shrewd opening in 10 words")
    main_argument: str = Field(description="The journalist personal main argument or thesis expressed in first person")
    supporting_points_dev: List[str] = Field(
        description="A list of paragraphs showcasing the supporting points that back up the main argument or thesis"
    )
    closing_statement: str = Field(description="A strong closing statement that reinforces the main argument")

class CronacaSchema(BaseModel):
    occhiello: str = Field(description="A brief introductory phrase that sets the context in markdown format (*italic*)")
    title: str = Field(description="An objective title that tells Who, What, When, Where in 10 words in markdown format (# heading 1)")
    catenaccio: str = Field(description="A brief summary in 20 words that provides additional context to the title in markdown format (**bold**)")
    body: List[str] = Field(
        description="A list of paragraphs in markdown format organized following the 5-W philosophy: what, who, when, where, why"
    )

class QandASchema(BaseModel):
    question: str = Field(description="The question asked in the interview in markdown format (**bold**)")
    answer: str = Field(description="The answer provided by the interviewee")
    interruptions: Optional[List[Dict[str, str]]] = Field(
        description="Optional list of interruptions during the Q&A exchange, each with 'by' and 'text' fields",
        default=None
    )

class IntervistaSchema(BaseModel):
    title: str = Field(description="A shrewd title for the interview in markdown format (# heading 1)")
    introduction: str = Field(description="A brief introduction presenting the interviewee and their relevance")
    q_and_a: List[QandASchema] = Field(description="List of question and answer exchanges")

class SourceExtractedDateSchema(BaseModel):
    publication_date: str = Field(description="The publication date of the source in 'yyyy/mm/dd' format")

    @field_validator("publication_date")
    def validate_publication_date(cls, v):
        if not re.match(r"^\d{4}/\d{2}/\d{2}$", v):
            raise ValueError("publication_date must be in 'yyyy/mm/dd' format")
        return v
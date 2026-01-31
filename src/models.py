from typing import TypedDict, List, Optional
from pydantic import BaseModel, Field
from dataclasses import dataclass

@dataclass
class RoomElement(BaseModel):
    type: str = Field(description="Type: wall, door, chest")
    x: int = Field(description="X coordinate")
    y: int = Field(description="Y coordinate")

@dataclass
class RoomAnalysis(BaseModel):
    elements: List[RoomElement] = Field(description="List of objects")
    x_length: int = Field(description="Matrix x size (west to east)")
    y_length: int = Field(description="Matrix y size (south to north)")
    reasoning: str = Field(description="Reasoning data")

@dataclass
class RoomState(TypedDict):
    description: str
    llm_response: str
    parsed_elements: List[dict]
    layout: List[List[str]]
    visualization: str
    dimensions: dict
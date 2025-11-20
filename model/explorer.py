from pydantic import BaseModel
from typing import Optional


class Explorer(BaseModel):
    name: str
    country: str
    description: Optional[str] = None

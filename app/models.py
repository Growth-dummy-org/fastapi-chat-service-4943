from pydantic import BaseModel


class Chat(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None

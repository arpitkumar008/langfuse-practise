from pydantic import BaseModel, Field


class PurchaseItem(BaseModel):
    name: str = Field(description="Item name exactly as it appears in the purchase history")


class Answer(BaseModel):
    answer: str = Field(description="The message to show the user")
    conversation: bool = Field(
        description="True if a reply from the user is needed, False if the chat is finished"
    )

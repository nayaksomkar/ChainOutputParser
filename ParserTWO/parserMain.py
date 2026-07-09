from pydantic import BaseModel, Field


class TranscriptReview(BaseModel):
    """Schema for structured product review data extracted from a video transcript."""

    product_name: str = Field(description="Name of the product being reviewed")
    brand: str = Field(description="Brand or manufacturer of the product")
    category: str = Field(description="Product category (e.g., laptop, phone)")
    overall_sentiment: str = Field(
        description="Overall sentiment: Positive, Negative, or Neutral"
    )
    key_features: list[str] = Field(description="Key features mentioned in the review")
    pros: list[str] = Field(description="Positive aspects highlighted")
    cons: list[str] = Field(description="Negative aspects or drawbacks mentioned")
    rating: str = Field(description="Any rating or score given (e.g., 4/5, 8.5/10)")
    summary: str = Field(description="Concise review summary")

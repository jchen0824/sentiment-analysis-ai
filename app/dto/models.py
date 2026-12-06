"""Data Transfer Objects for the sentiment analysis API."""

from typing import Annotated, Literal

from pydantic import BaseModel, StringConstraints


class HealthResponse(BaseModel):
    status: Literal["ok"]


class TopicSentiment(BaseModel):
    topic: str
    sentiment: Literal["positive", "negative", "neutral"]
    evidence: str


class SentimentAnalysisRequest(BaseModel):
    transcript: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class SentimentAnalysisResponse(BaseModel):
    topics: list[TopicSentiment]


def validate_sentiment_analysis_response(
    response: SentimentAnalysisResponse, request: SentimentAnalysisRequest
) -> bool:
    """validate that each quote appears verbatim in the transcript"""
    for topic in response.topics:
        evidence = topic.evidence.strip('"')
        if not evidence.strip() or evidence not in request.transcript:
            return False
    return True

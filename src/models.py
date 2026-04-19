# src/models.py
from dataclasses import dataclass, field
from typing import List
from datetime import datetime


@dataclass
class ClassificationResult:
    category: str
    product_name: str
    issue_type: str
    urgency: str
    confidence: float


@dataclass
class ParallelAnalysisResult:
    sentiment: str
    keywords: List[str]
    priority_score: str


@dataclass
class Ticket:
    ticket_id: str
    raw_message: str
    received_at: datetime
    cleaned_message: str = ""
    classification: ClassificationResult = None
    draft_response: str = ""
    parallel_analysis: ParallelAnalysisResult = None
    final_response: str = ""
    reflection_log: List[str] = field(default_factory=list)
    
    def __post_init__(self):
        if self.classification is None:
            self.classification = ClassificationResult("", "", "", "", 0.0)
        if self.parallel_analysis is None:
            self.parallel_analysis = ParallelAnalysisResult("", [], "")
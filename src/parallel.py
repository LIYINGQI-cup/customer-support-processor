# src/parallel.py
import asyncio
import json
import logging
from src.models import Ticket, ParallelAnalysisResult
from src.prompts import SENTIMENT_PROMPT, KEYWORDS_PROMPT, PRIORITY_PROMPT

logger = logging.getLogger(__name__)


class Parallelizer:
    def __init__(self, client, model: str):
        self.client = client
        self.model = model
    
    async def run(self, ticket: Ticket) -> Ticket:
        logger.info(" [Parallelization] Starting 3 concurrent tasks")
        start = asyncio.get_event_loop().time()
        
        results = await asyncio.gather(
            self._sentiment(ticket.cleaned_message),
            self._keywords(ticket.cleaned_message),
            self._priority(ticket.cleaned_message, ticket.classification.urgency)
        )
        
        elapsed = asyncio.get_event_loop().time() - start
        ticket.parallel_analysis = ParallelAnalysisResult(
            sentiment=results[0], keywords=results[1], priority_score=results[2]
        )
        logger.info(f"    All tasks completed ({elapsed:.3f}s)")
        logger.info(f"   → Sentiment: {results[0]}, Priority: {results[2]}")
        return ticket
    
    async def _sentiment(self, msg: str) -> str:
        logger.info("      Task 1: Sentiment analysis STARTED")
        resp = await self.client.chat.completions.create(
            model=self.model, messages=[{"role": "user", "content": SENTIMENT_PROMPT.format(message=msg)}],
            temperature=0.1, max_tokens=10
        )
        result = resp.choices[0].message.content.strip().lower()
        logger.info(f"     ✓ Task 1: Sentiment analysis COMPLETED → {result}")
        return result
    
    async def _keywords(self, msg: str) -> list:
        logger.info("     Task 2: Keyword extraction STARTED")
        resp = await self.client.chat.completions.create(
            model=self.model, messages=[{"role": "user", "content": KEYWORDS_PROMPT.format(message=msg)}],
            temperature=0.2, max_tokens=200
        )
        try:
            result = json.loads(resp.choices[0].message.content.strip())
        except:
            result = ["issue", "help"]
        logger.info(f"     ✓ Task 2: Keyword extraction COMPLETED → {result}")
        return result
    
    async def _priority(self, msg: str, current: str) -> str:
        logger.info("      Task 3: Priority scoring STARTED")
        resp = await self.client.chat.completions.create(
            model=self.model, messages=[{"role": "user", "content": PRIORITY_PROMPT.format(message=msg, current_priority=current)}],
            temperature=0.1, max_tokens=10
        )
        result = resp.choices[0].message.content.strip().lower()
        logger.info(f"     ✓ Task 3: Priority scoring COMPLETED → {result}")
        return result
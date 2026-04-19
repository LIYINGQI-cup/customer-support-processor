# src/reflection.py
import asyncio
import logging
from src.models import Ticket
from src.prompts import CRITIQUE_PROMPT, IMPROVE_PROMPT

logger = logging.getLogger(__name__)


class ReflectionLoop:
    def __init__(self, client, model: str):
        self.client = client
        self.model = model
    
    async def run(self, ticket: Ticket) -> Ticket:
        logger.info(" [Reflection] Self-improvement loop (2 iterations)")
        current = ticket.draft_response
        
        for i in range(1, 3):
            logger.info(f"    Iteration {i}/2")
            critique = await self._critique(ticket, current)
            logger.info(f"      Critique: {critique[:80]}...")
            improved = await self._improve(ticket, current, critique)
            change = f"Added {len(improved)-len(current)} chars" if len(improved) > len(current) else "Content optimized"
            logger.info(f"      Improvement: {change}")
            ticket.reflection_log.append(f"Iteration{i}: {change}")
            current = improved
            await asyncio.sleep(0.1)
        
        ticket.final_response = current
        logger.info(f"    Reflection complete: {len(ticket.draft_response)} → {len(current)} chars")
        return ticket
    
    async def _critique(self, ticket: Ticket, response: str) -> str:
        prompt = CRITIQUE_PROMPT.format(
            original_message=ticket.cleaned_message,
            category=ticket.classification.category,
            sentiment=ticket.parallel_analysis.sentiment,
            response=response
        )
        resp = await self.client.chat.completions.create(
            model=self.model, messages=[{"role": "user", "content": prompt}],
            temperature=0.4, max_tokens=300
        )
        return resp.choices[0].message.content.strip()
    
    async def _improve(self, ticket: Ticket, current: str, critique: str) -> str:
        prompt = IMPROVE_PROMPT.format(
            original_message=ticket.cleaned_message,
            current_response=current,
            critique=critique
        )
        resp = await self.client.chat.completions.create(
            model=self.model, messages=[{"role": "user", "content": prompt}],
            temperature=0.6, max_tokens=1000
        )
        return resp.choices[0].message.content.strip()
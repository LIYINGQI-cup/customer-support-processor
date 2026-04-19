# main.py
"""
Automated Customer Support Ticket Processor - Ollama Local Mode
Implements 4 LLM patterns: Prompt Chaining, Routing, Parallelization, Reflection
"""

import asyncio
import logging
from datetime import datetime
from openai import AsyncOpenAI

from src.models import Ticket
from src.chain import PromptChaining
from src.router import Router
from src.parallel import Parallelizer
from src.reflection import ReflectionLoop
from src.prompts import TECHNICAL_PROMPT, BILLING_PROMPT, COMPLAINT_PROMPT, GENERAL_PROMPT

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', datefmt='%H:%M:%S')
logger = logging.getLogger(__name__)

BRANCH_PROMPTS = {
    "technical": TECHNICAL_PROMPT,
    "billing": BILLING_PROMPT,
    "complaint": COMPLAINT_PROMPT,
    "general": GENERAL_PROMPT
}


class CustomerSupportProcessor:
    def __init__(self):
        self.client = AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama", timeout=120.0)
        self.model = "qwen2.5:7b"
        self.chain = PromptChaining(self.client, self.model)
        self.router = Router()
        self.parallel = Parallelizer(self.client, self.model)
        self.reflection = ReflectionLoop(self.client, self.model)
        logger.info(f" Using Ollama model: {self.model}")

    async def process_ticket(self, raw_message: str, ticket_id: str = None) -> Ticket:
        if ticket_id is None:
            ticket_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        ticket = Ticket(ticket_id=ticket_id, raw_message=raw_message, received_at=datetime.now())

        logger.info(f"\n{'='*60}")
        logger.info(f" Processing Ticket [{ticket_id}]")
        logger.info(f" Message: {raw_message[:80]}...")
        logger.info(f"{'='*60}")

        ticket = await self.chain.run(ticket, BRANCH_PROMPTS)      # Pattern 1
        await self.router.route(ticket)                            # Pattern 2
        ticket = await self.parallel.run(ticket)                   # Pattern 3
        ticket = await self.reflection.run(ticket)                 # Pattern 4

        logger.info(f"{'='*60}\n")
        return ticket


async def main():
    print("\n" + "="*60)
    print("Customer Support Ticket Processor (Ollama + Qwen2.5)")
    print("="*60)
    print("\n 4 Patterns: 1️⃣Prompt Chaining 2️⃣Routing 3️⃣Parallelization 4️⃣Reflection")
    print("="*60)
    print("\n  Make sure Ollama is running: ollama serve")
    print("   Make sure model is downloaded: ollama pull qwen2.5:7b")
    input("\nPress Enter to continue...")

    processor = CustomerSupportProcessor()
    result = await processor.process_ticket(
        "My laptop won't turn on after the latest update. Pls help!",
        "TEST001"
    )

    print("\n" + "="*60)
    print(" BEFORE vs AFTER REFLECTION (Pattern 4 Requirement)")
    print("="*60)
    print(f"\n BEFORE:\n{result.draft_response}")
    print(f"\n AFTER:\n{result.final_response}")
    print(f"\n Improvement: {len(result.draft_response)} → {len(result.final_response)} chars")
    for log in result.reflection_log:
        print(f"   • {log}")
    print("\n" + "="*60)
    print(" Complete - All 4 Patterns Demonstrated")
    print("="*60)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
    
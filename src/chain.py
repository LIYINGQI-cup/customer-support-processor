# src/chain.py
import json
import logging
from src.models import Ticket, ClassificationResult
from src.prompts import PREPROCESS_PROMPT, CLASSIFY_PROMPT

logger = logging.getLogger(__name__)


class PromptChaining:
    def __init__(self, client, model: str):
        self.client = client
        self.model = model
    
    async def step1_preprocess(self, ticket: Ticket) -> Ticket:
        logger.info("[Chain-Step1] Preprocessing")
        prompt = PREPROCESS_PROMPT.format(raw_message=ticket.raw_message)
        resp = await self.client.chat.completions.create(
            model=self.model, messages=[{"role": "user", "content": prompt}], temperature=0.3
        )
        ticket.cleaned_message = resp.choices[0].message.content.strip()
        logger.info(f"   Output: {ticket.cleaned_message[:50]}...")
        return ticket
    
    async def step2_classify(self, ticket: Ticket) -> Ticket:
        logger.info(" [Chain-Step2] Classification")
        
      
        prompt = CLASSIFY_PROMPT.replace("{cleaned_message}", ticket.cleaned_message)
        
        resp = await self.client.chat.completions.create(
            model=self.model, messages=[{"role": "user", "content": prompt}], temperature=0.2
        )
        content = resp.choices[0].message.content.strip()
        
        # 提取 JSON
        start = content.find('{')
        end = content.rfind('}') + 1
        if start != -1 and end > start:
            json_str = content[start:end]
            result = json.loads(json_str)
        else:
            # 如果找不到 JSON，使用默认值
            result = {"category": "general", "product_name": "unknown", 
                     "issue_type": "general inquiry", "urgency": "medium", "confidence": 0.5}
        
        ticket.classification = ClassificationResult(
            category=result.get("category", "general"),
            product_name=result.get("product_name", "unknown"),
            issue_type=result.get("issue_type", "inquiry"),
            urgency=result.get("urgency", "medium"),
            confidence=result.get("confidence", 0.5)
        )
        logger.info(f"   Category: {ticket.classification.category}")
        return ticket
    
    async def step3_generate_draft(self, ticket: Ticket, branch_prompts: dict) -> Ticket:
        logger.info("[Chain-Step3] Generating draft response")
        category = ticket.classification.category
        prompt = branch_prompts.get(category, branch_prompts["general"]).format(
            product_name=ticket.classification.product_name,
            issue_type=ticket.classification.issue_type,
            original_message=ticket.cleaned_message
        )
        resp = await self.client.chat.completions.create(
            model=self.model, messages=[{"role": "user", "content": prompt}], temperature=0.7
        )
        ticket.draft_response = resp.choices[0].message.content
        logger.info(f"   Length: {len(ticket.draft_response)} chars")
        return ticket
    
    async def run(self, ticket: Ticket, branch_prompts: dict) -> Ticket:
        ticket = await self.step1_preprocess(ticket)
        ticket = await self.step2_classify(ticket)
        ticket = await self.step3_generate_draft(ticket, branch_prompts)
        return ticket
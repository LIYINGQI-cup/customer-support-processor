# src/prompts.py

PREPROCESS_PROMPT = """Clean and normalize the following message. Fix typos, expand abbreviations (pls->please). Return ONLY the cleaned message:

Raw message: "{raw_message}"""

CLASSIFY_PROMPT = """Analyze this message and return JSON only:

Message: "{cleaned_message}"

{
    "category": "technical" or "billing" or "general" or "complaint",
    "product_name": "product name",
    "issue_type": "issue description",
    "urgency": "low" or "medium" or "high",
    "confidence": 0.0-1.0
}"""

TECHNICAL_PROMPT = """You are a technical support specialist. Generate a response (include empathy, 3-5 troubleshooting steps, escalation path):

Product: {product_name}
Issue: {issue_type}
Message: {original_message}"""

BILLING_PROMPT = """You are a billing agent. Generate a response (include refund policy, next steps, timeline):

Issue: {issue_type}
Message: {original_message}"""

COMPLAINT_PROMPT = """You are a customer experience manager. Generate a response (include apology, compensation, escalation):

Message: {original_message}"""

GENERAL_PROMPT = """You are a customer service representative. Answer the question (include FAQ references):

Question: {original_message}"""

SENTIMENT_PROMPT = """Analyze sentiment, return ONLY one word (positive/neutral/negative):

Message: "{message}"

Sentiment:"""

KEYWORDS_PROMPT = """Extract 3-5 keywords, return as JSON list:

Message: "{message}"

Output: ["keyword1", "keyword2"]"""

PRIORITY_PROMPT = """Rate priority (low/medium/high/urgent), return ONLY one word:

Message: "{message}"
Current priority: {current_priority}

Priority:"""

CRITIQUE_PROMPT = """Critique this response (2-3 sentences, focus on tone, completeness):

Original message: "{original_message}"
Category: {category}
Sentiment: {sentiment}
Response: {response}

Critique:"""

IMPROVE_PROMPT = """Improve the response based on the critique:

Original message: "{original_message}"
Current response: {current_response}
Critique: {critique}

Return ONLY the improved response:"""
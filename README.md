markdown
# Customer Support Ticket Processor

An automated customer support ticket processing system implementing 4 advanced LLM patterns using Ollama + Qwen2.5-7B.

## Project Structure
customer-support-processor/
├── main.py
└── src/
├── _init_.py
├── chain.py # Pattern 1: Prompt Chaining
├── router.py # Pattern 2: Routing
├── parallel.py # Pattern 3: Parallelization
├── reflection.py # Pattern 4: Reflection
├── models.py # Data Models
└── prompts.py # Prompt Templates

text

## 4 LLM Patterns Implemented

| Pattern | Description | Implementation |
|---------|-------------|----------------|
| 1. Prompt Chaining | 3 sequential LLM calls: Preprocess -> Classify -> Generate | src/chain.py |
| 2. Routing | 4 dynamic branches: Technical/Billing/Complaint/General | src/router.py |
| 3. Parallelization | 3 concurrent tasks: Sentiment/Keywords/Priority | src/parallel.py |
| 4. Reflection | 2 self-improvement iterations with before/after comparison | src/reflection.py |

## Architecture Diagram
Input Message
|
v
[Prompt Chaining] Step1:Preprocess -> Step2:Classify -> Step3:Generate Draft
|
v
[Routing] Technical/Billing/Complaint/General -> Specialized Branch
|
v
[Parallelization] Sentiment + Keywords + Priority (asyncio.gather)
|
v
[Reflection] Iteration1:Critique -> Improve -> Iteration2:Critique -> Improve
|
v
Final Response Output

text

## Installation

### Prerequisites

- Python 3.8+
- Ollama (https://ollama.com)

### Step 1: Install Ollama
Visit https://ollama.com and download for your OS
text

### Step 2: Download Model
ollama pull qwen2.5:7b

text

### Step 3: Start Ollama Service

Open a new terminal and run:
ollama serve

text

### Step 4: Install Python Dependency
pip install openai

text

### Step 5: Run the Application
python main.py

text

## Sample Input/Output

### Input Message
My laptop won't turn on after the latest update. Pls help!

text

### Console Output
======================================================================
Processing Ticket [TEST001]
Message: My laptop won't turn on after the latest update. Pls help!
======================================================================

[Chain-Step1] Preprocessing
Output: My laptop will not turn on after the latest update. Please help.

[Chain-Step2] Classification
Category: technical

[Chain-Step3] Generating draft response
Length: 2402 chars

[Routing] Decision: Technical Support
SLA: 2 hours

[Parallelization] Starting 3 concurrent tasks
Task 1: Sentiment analysis STARTED
Task 2: Keyword extraction STARTED
Task 3: Priority scoring STARTED
Task 1: Sentiment analysis COMPLETED -> negative
Task 2: Keyword extraction COMPLETED -> ['laptop', 'update', 'turn']
Task 3: Priority scoring COMPLETED -> urgent
All tasks completed (0.812s)
Sentiment: negative, Priority: urgent

[Reflection] Self-improvement loop (2 iterations)
Iteration 1/2
Critique: Response is good but could be more concise...
Improvement: Added 14 chars
Iteration 2/2
Critique: Quality is good
Improvement: Content optimized
Reflection complete: 2402 -> 1307 chars

======================================================================
BEFORE vs AFTER REFLECTION
======================================================================

BEFORE: 2402 chars
AFTER: 1307 chars
Improvement: 2402 -> 1307 chars

======================================================================
Complete - All 4 Patterns Demonstrated
======================================================================

text

## Git Branch Structure
main (stable, reviewed version)
^
|
develop (active development branch)
^
|
feature/prompt-chaining
feature/routing
feature/parallelization
feature/reflection

text

### Branch Management Commands
Create develop branch
git checkout -b develop

Create feature branches
git checkout -b feature/prompt-chaining develop
git checkout -b feature/routing develop
git checkout -b feature/parallelization develop
git checkout -b feature/reflection develop

Merge to develop
git checkout develop
git merge feature/prompt-chaining
git merge feature/routing
git merge feature/parallelization
git merge feature/reflection

Merge to main
git checkout main
git merge develop

text

## Console Output Requirements Checklist

| Requirement | Status | Evidence |
|-------------|--------|----------|
| Sequential step chain | Yes | [Chain-Step1] -> [Chain-Step2] -> [Chain-Step3] |
| Routing decision and branch | Yes | [Routing] Decision: Technical Support |
| Parallel tasks start/complete | Yes | 3 concurrent tasks executed |
| Reflection before/after comparison | Yes | 2402 chars -> 1307 chars |

## Technologies Used

- Python 3.8+ - Core language
- Ollama - Local LLM runtime
- Qwen2.5-7B - Open source LLM model
- asyncio - Concurrent task execution
- OpenAI SDK - API compatibility layer

## Author

[Li Yingqi]
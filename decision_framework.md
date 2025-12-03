# ML Approach Decision Framework
## Quick Decision Tree
Start here: What are you trying to do?
├─ Need access to specific/current information?
│  └─ YES → Use RAG
│  └─ NO → Continue
│
├─ Need consistent, specific output format?
│  ├─ For <10k examples → Prompt Engineering
│  └─ For >10k examples → Consider Fine-tuning
│
├─ Task is highly domain-specific?
│  ├─ Existing models work okay → Prompt Engineering + RAG
│  └─ Existing models fail → Fine-tuning or Custom Model
│
└─ General task, varied inputs?
   └─ Prompt Engineering
## Detailed Framework
### 1. Prompt Engineering
**When to use:**
- General tasks (summarization, translation, classification)
- Requirements change frequently
- Small to medium scale (<1M requests/day)
- Quick iteration needed
- Budget-conscious
**When NOT to use:**
- Need very specific format (e.g., structured JSON with exact schema)
- Task highly domain-specific (legal, medical, proprietary)
- Latency critical (<50ms)
**Cost:** $0.50 - $5 per 1M tokens
**Example:** Meeting summarization, email drafting, code explanation
### 2. RAG (Retrieval-Augmented Generation)
**When to use:**
- Need access to private/current information
- Knowledge base exists or can be created
- Information changes over time
- Want to cite sources
- Need factual accuracy on specific topics
**When NOT to use:**
- Information fits in context window
- No clear knowledge base
- Real-time data not needed
**Cost:** $1-10 per 1M queries (vector DB + embeddings + LLM)
**Example:** Internal documentation Q&A, customer support, research assistant
### 3. Fine-tuning
**When to use:**
- Specific output format required (e.g., structured data)
- Have 1000+ high-quality examples
- Task performance critical
- Cost savings at scale (fine-tuned models cheaper per token)
- Domain-specific language/style
**When NOT to use:**
- <100 examples
- Requirements change often
- Prompt engineering works well enough
- Can't afford 2-4 week development time
**Cost:** $1000-10000 upfront, then $1-2 per 1M tokens
**Example:** Product categorization, specialized code generation, custom classification
### 4. Custom Model
**When to use:**
- Completely novel task
- Competitive advantage depends on it
- Need full control
- Existing models fundamentally don't work
- Have ML team and resources
**When NOT to use:**
- Pretty much always try other approaches first
- Unless you're OpenAI/Anthropic/Google scale
**Cost:** $100k+ and months of work
**Example:** Novel architecture for specific domain, proprietary recommendation system
## Real Examples from Amazon Context
### Use Case 1: Multilingual Product Descriptions
**Requirement:** Generate French/Spanish product descriptions for 10M products
**Analysis:**
- Scale: Very high
- Format: Specific but flexible
- Quality: Must be high
- Languages: Well-supported
**Recommendation:** Start with Prompt Engineering + Quality Review
- If quality sufficient: Scale with prompt engineering
- If quality issues: Fine-tune on 10k best examples
- Why: Prompt engineering likely sufficient for major languages, cost-effective at scale with caching
### Use Case 2: Customer Support Ticket Classification
**Requirement:** Classify into 50 categories, 99%+ accuracy
**Analysis:**
- Scale: High
- Format: Very specific (fixed categories)
- Quality: Critical
- Have historical data: Yes (millions of tickets)
**Recommendation:** Fine-tune
- Use 10k labeled examples per major category
- Fall back to prompt engineering for edge cases
- Why: High accuracy requirement + specific format + large labeled dataset = ideal for fine-tuning
### Use Case 3: Internal Documentation Q&A
**Requirement:** Answer questions about Amazon processes/policies
**Analysis:**
- Need current information: Yes
- Information changes: Yes
- Format: Natural language
- Sources matter: Yes
**Recommendation:** RAG
- Build vector DB of internal docs
- Update weekly
- Cite sources in responses
- Why: Need access to specific, current, private information
## Cost Comparison Example
Task: Generate 1M product summaries
| Approach | One-time Cost | Per-Request Cost | Total (1M) | Time to Deploy |
|----------|---------------|------------------|------------|----------------|
| Prompt Engineering | $0 | $0.003 | $3,000 | 1 day |
| RAG | $1,000 | $0.005 | $6,000 | 1 week |
| Fine-tuning | $5,000 | $0.001 | $6,000 | 3 weeks |
Decision: Start with prompt engineering, fine-tune if scaling to 10M+
## Checklist for Your Use Case
- [ ] Clearly defined inputs and outputs?
- [ ] Quality threshold specified?
- [ ] Scale requirements known?
- [ ] Budget allocated?
- [ ] Timeline defined?
- [ ] Training data available (if needed)?
- [ ] Success metrics defined?
- [ ] Maintenance plan considered?
## Next Steps
1. Document your use case using the template above
2. Run it through the ML Approach Selector tool
3. Build MVP with recommended approach
4. Measure success metrics
5. Iterate or pivot if needed

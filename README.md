# ML Approach Selector

An AI-powered tool that helps you choose the right ML/AI approach for your use case. Get expert recommendations on whether to use Prompt Engineering, RAG, Fine-tuning, or Custom Models.

## Features

- **Use Case Analysis**: Comprehensive analysis of your ML requirements
- **Approach Recommendation**: Expert recommendation with justification
- **Implementation Planning**: High-level steps, timeline, and cost estimates
- **Comparison Tables**: Detailed comparison across all approaches
- **Alternative Analysis**: Trade-offs for other potential approaches

## Installation

1. Clone the repository:
```bash
git clone https://github.com/umehrotr/ml-approach-selector.git
cd ml-approach-selector
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your Anthropic API key:
```bash
export ANTHROPIC_API_KEY="your-api-key"
```

Or create a `.env` file:
```
ANTHROPIC_API_KEY=your-api-key
```

## Usage

```bash
python ml_approach_selector.py
```

### Interactive Mode

The tool provides example use cases or you can enter your own:

```
ML Approach Selection Tool
============================================================

Example use cases:
1. Generate product descriptions from specifications for 1M products in 5 languages
2. Classify customer support tickets into 20 categories with 95%+ accuracy
3. Answer questions about our internal documentation
4. Generate personalized email content for marketing campaigns
5. Detect fraudulent transactions in real-time

Enter your use case (or choose 1-5):
>
```

### Programmatic Usage

```python
from ml_approach_selector import MLApproachSelector

selector = MLApproachSelector()

# Get recommendation
result = selector.analyze_use_case("Your use case description here")
print(result["analysis"])

# Get comparison table
comparison = selector.compare_approaches("Your use case")
print(comparison)
```

## Output

The tool provides:

1. **Use Case Understanding**: Core task, I/O format, scale & quality requirements
2. **Recommended Approach**: Prompt Engineering, RAG, Fine-tuning, or Custom Model
3. **Justification**: Key factors driving the recommendation
4. **Implementation Plan**: Steps, timeline, cost, and resources
5. **Alternatives**: Other approaches and their trade-offs
6. **Success Metrics**: How to measure success

Results are saved to a markdown file for future reference.

## Decision Framework

See `decision_framework.md` for a comprehensive guide on choosing between:
- **Prompt Engineering**: Quick, flexible, no training data needed
- **RAG**: When you need grounding in specific documents
- **Fine-tuning**: When you need consistent style/format or domain expertise
- **Custom Models**: When you need full control or have unique requirements

## License

MIT


import anthropic
import os
from dotenv import load_dotenv
load_dotenv()
class MLApproachSelector:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
    
    def analyze_use_case(self, description: str) -> dict:
        """
        Analyze a use case and recommend the best ML approach
        """
        prompt = f"""Analyze this ML/AI use case and recommend the best approach.
Use Case Description:
{description}
Provide your analysis in this structured format:
1. USE CASE UNDERSTANDING:
   - Core task
   - Input/output format
   - Scale requirements
   - Quality requirements
2. RECOMMENDED APPROACH:
   Choose ONE: Prompt Engineering, RAG, Fine-tuning, or Custom Model
   
3. JUSTIFICATION:
   - Why this approach?
   - What are the key factors?
   
4. IMPLEMENTATION PLAN:
   - High-level steps
   - Estimated timeline
   - Estimated cost
   - Required resources
5. ALTERNATIVE APPROACHES:
   - What else could work?
   - Trade-offs
6. SUCCESS METRICS:
   - How to measure if this works?
Be specific and practical."""
        message = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2500,
            system="You are an ML engineering consultant with deep expertise in LLMs, RAG, fine-tuning, and model development. Give practical, cost-effective advice.",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return {
            "analysis": message.content[0].text,
            "use_case": description
        }
    
    def compare_approaches(self, use_case: str) -> str:
        """
        Generate detailed comparison table
        """
        prompt = f"""For this use case, create a detailed comparison table:
Use Case: {use_case}
Create a comparison across these dimensions:
- Setup Time
- Development Time
- Cost (one-time and ongoing)
- Quality/Accuracy Expected
- Flexibility/Adaptability
- Maintenance Burden
- Scaling Complexity
- When to Use
- When NOT to Use
Format as a clear markdown table."""
        message = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
def main():
    selector = MLApproachSelector()
    
    # Interactive mode
    print("ML Approach Selection Tool")
    print("="*60)
    
    examples = [
        "Generate product descriptions from specifications for 1M products in 5 languages",
        "Classify customer support tickets into 20 categories with 95%+ accuracy",
        "Answer questions about our internal documentation",
        "Generate personalized email content for marketing campaigns",
        "Detect fraudulent transactions in real-time"
    ]
    
    print("\nExample use cases:")
    for i, ex in enumerate(examples, 1):
        print(f"{i}. {ex}")
    
    print("\nEnter your use case (or choose 1-5):")
    user_input = input("> ")
    
    if user_input.isdigit() and 1 <= int(user_input) <= 5:
        use_case = examples[int(user_input) - 1]
    else:
        use_case = user_input
    
    print("\n" + "="*60)
    print("ANALYZING USE CASE...")
    print("="*60 + "\n")
    
    # Get recommendation
    result = selector.analyze_use_case(use_case)
    print(result["analysis"])
    
    print("\n" + "="*60)
    print("DETAILED COMPARISON")
    print("="*60 + "\n")
    
    # Get comparison table
    comparison = selector.compare_approaches(use_case)
    print(comparison)
    
    # Save results
    filename = f"ml_approach_analysis_{use_case[:30].replace(' ', '_')}.md"
    with open(filename, "w") as f:
        f.write(f"# ML Approach Analysis\n\n")
        f.write(f"## Use Case\n{use_case}\n\n")
        f.write(f"## Recommendation\n\n{result['analysis']}\n\n")
        f.write(f"## Detailed Comparison\n\n{comparison}")
    
    print(f"\n✅ Analysis saved to {filename}")
if __name__ == "__main__":
    main()

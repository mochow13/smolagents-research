#!/usr/bin/env python3
"""
Simple calculation to get the math result while we fix the smolagents issue
"""

def main():
    # Direct calculation
    result = 23874928374 * 87129349234
    print(f"Direct calculation: 23874928374 × 87129349234 = {result:,}")
    
    # Also test with your proxy server using user-only messages
    try:
        import litellm
        response = litellm.completion(
            model="litellm_proxy/openai/anthropic::2024-10-22::claude-3-5-sonnet-latest",
            api_base="http://localhost:4000",
            api_key="noop",
            messages=[
                {"role": "user", "content": "Calculate 23874928374 times 87129349234. Show your work."}
            ]
        )
        print(f"\nLLM calculation: {response.choices[0].message.content}")
    except Exception as e:
        print(f"\nLLM calculation failed: {e}")

if __name__ == "__main__":
    main()

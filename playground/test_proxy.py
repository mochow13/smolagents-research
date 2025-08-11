#!/usr/bin/env python3
"""
Simple test to verify proxy server system role support
"""
import litellm

def test_proxy_system_role():
    """Test if the proxy server supports system roles"""
    try:
        response = litellm.completion(
            model="litellm_proxy/openai/anthropic::2024-10-22::claude-3-5-sonnet-latest",
            api_base="http://localhost:4000",
            api_key="noop",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "What is 2 + 2?"}
            ]
        )
        print("✅ System role test PASSED")
        print(f"Response: {response.choices[0].message.content}")
        return True
    except Exception as e:
        print("❌ System role test FAILED")
        print(f"Error: {e}")
        return False

def test_proxy_user_only():
    """Test if the proxy server works with user role only"""
    try:
        response = litellm.completion(
            model="litellm_proxy/openai/anthropic::2024-10-22::claude-3-5-sonnet-latest",
            api_base="http://localhost:4000",
            api_key="noop",
            messages=[
                {"role": "user", "content": "You are a helpful assistant. What is 2 + 2?"}
            ]
        )
        print("✅ User-only test PASSED")
        print(f"Response: {response.choices[0].message.content}")
        return True
    except Exception as e:
        print("❌ User-only test FAILED")
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("Testing proxy server compatibility...")
    print("\n1. Testing system role support:")
    system_works = test_proxy_system_role()
    
    print("\n2. Testing user-only messages:")
    user_works = test_proxy_user_only()
    
    print(f"\n--- Results ---")
    print(f"System role support: {'✅' if system_works else '❌'}")
    print(f"User-only messages: {'✅' if user_works else '❌'}")
    
    if not system_works and user_works:
        print("\n🔧 SOLUTION: Your proxy server doesn't support system roles.")
        print("   You need to either:")
        print("   1. Update your proxy server configuration to enable system roles")
        print("   2. Use a different model approach that doesn't require system roles")
        print("   3. Use smolagents with a direct model connection instead of proxy")

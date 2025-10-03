#!/usr/bin/env python3

import os
from dotenv import load_dotenv
from openai import OpenAI
import httpx

# Load environment variables
load_dotenv()

def test_openai_simple():
    """Test OpenAI API with simple request"""
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ OPENAI_API_KEY not found")
        return False
    
    print(f"✅ API Key found: {api_key[:10]}...")
    
    try:
        # Create isolated client
        http_client = httpx.Client(timeout=30.0)
        client = OpenAI(
            api_key=api_key,
            http_client=http_client
        )
        
        print("✅ OpenAI client created successfully")
        
        # Test with simple request
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Say 'Hello, AI is working!'"}
            ],
            max_tokens=50
        )
        
        print(f"✅ AI Response: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing OpenAI API...")
    test_openai_simple()

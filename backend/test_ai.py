#!/usr/bin/env python3
"""
Test script to verify OpenAI API integration
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_openai_key():
    """Test if OpenAI API key is loaded"""
    openai_key = os.getenv('OPENAI_API_KEY')
    if openai_key:
        print('✅ OpenAI API key found!')
        print(f'Key starts with: {openai_key[:10]}...')
        return True
    else:
        print('❌ OpenAI API key not found in environment')
        return False

def test_openai_client():
    """Test OpenAI client initialization"""
    try:
        from openai import OpenAI
        openai_key = os.getenv('OPENAI_API_KEY')
        client = OpenAI(api_key=openai_key)
        print('✅ OpenAI client initialized successfully')
        return client
    except Exception as e:
        print(f'❌ Error initializing OpenAI client: {e}')
        return None

def test_ai_summary_generation():
    """Test AI summary generation with sample data"""
    try:
        from app.utils.ai_summary_generator import generate_ai_summary
        
        # Sample student data
        sample_student = {
            'name': 'Test Student',
            'status': 'Exploring',
            'school_year': 'Senior',
            'gpa': 3.8,
            'sat_score': 1400,
            'preferred_majors': ['Computer Science', 'Engineering'],
            'preferred_states': ['California', 'Texas'],
            'tuition_budget': 50000,
            'class_size_preference': 'Medium',
            'tags': ['High Achiever', 'STEM Focused']
        }
        
        print('🧪 Testing AI summary generation...')
        summary = generate_ai_summary(sample_student)
        print('✅ AI summary generated successfully!')
        print(f'Summary preview: {summary[:100]}...')
        return True
        
    except Exception as e:
        print(f'❌ Error generating AI summary: {e}')
        return False

def main():
    """Run all tests"""
    print("🤖 Testing OpenAI AI Integration")
    print("=" * 40)
    
    # Test 1: Check API key
    if not test_openai_key():
        return False
    
    # Test 2: Check client initialization
    client = test_openai_client()
    if not client:
        return False
    
    # Test 3: Test AI summary generation
    if not test_ai_summary_generation():
        return False
    
    print("\n🎉 All tests passed! Your AI integration is working correctly.")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

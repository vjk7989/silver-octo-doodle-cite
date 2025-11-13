#!/usr/bin/env python3
"""
Test script to check available Gemini models
"""

import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/backend/.env')

api_key = os.environ.get('GEMINI_API_KEY')
print(f"API Key configured: {'Yes' if api_key else 'No'}")

if api_key:
    genai.configure(api_key=api_key)
    
    print("\nAvailable models:")
    try:
        for model in genai.list_models():
            if 'generateContent' in model.supported_generation_methods:
                print(f"✅ {model.name} - {model.display_name}")
            else:
                print(f"❌ {model.name} - {model.display_name} (no generateContent)")
    except Exception as e:
        print(f"Error listing models: {e}")
        
    # Test specific model names
    test_models = [
        'gemini-1.5-flash',
        'gemini-1.5-flash-latest',
        'gemini-1.5-pro',
        'gemini-pro',
        'models/gemini-1.5-flash',
        'models/gemini-1.5-pro'
    ]
    
    print("\nTesting specific model names:")
    for model_name in test_models:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content("Hello")
            print(f"✅ {model_name}: Working")
        except Exception as e:
            print(f"❌ {model_name}: {str(e)}")
else:
    print("No API key found!")
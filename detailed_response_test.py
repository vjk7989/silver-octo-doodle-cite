#!/usr/bin/env python3
"""
Detailed response quality test for Legal Citation Assistant
"""

import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

BACKEND_URL = os.environ.get('REACT_APP_BACKEND_URL', 'http://localhost:8001')
API_BASE = f"{BACKEND_URL}/api"

def test_response_quality():
    """Test the quality and structure of API responses"""
    
    test_queries = [
        {
            "query": "What is Section 420 IPC?",
            "expected_keywords": ["420", "cheating", "ipc", "indian penal code", "dishonestly"]
        },
        {
            "query": "Explain Article 21 of Indian Constitution",
            "expected_keywords": ["article 21", "life", "liberty", "constitution", "fundamental right"]
        }
    ]
    
    for i, test in enumerate(test_queries, 1):
        print(f"\n{'='*60}")
        print(f"TEST {i}: {test['query']}")
        print('='*60)
        
        try:
            response = requests.post(f"{API_BASE}/chat", json={"query": test["query"]})
            
            if response.status_code == 200:
                data = response.json()
                legal_response = data['response']
                
                print(f"✅ Status: SUCCESS")
                print(f"📋 Citation: {legal_response.get('citation', 'N/A')}")
                print(f"📝 Title: {legal_response.get('title', 'N/A')}")
                print(f"🏛️ Court: {legal_response.get('court', 'N/A')}")
                print(f"📅 Date: {legal_response.get('date', 'N/A')}")
                print(f"📄 Description: {legal_response.get('description', 'N/A')[:200]}...")
                print(f"🔑 Key Points: {len(legal_response.get('keyPoints', []))} items")
                print(f"⚖️ Related Cases: {len(legal_response.get('relatedCases', []))} items")
                
                # Check for expected keywords
                full_text = (legal_response.get('citation', '') + ' ' + 
                           legal_response.get('description', '') + ' ' + 
                           legal_response.get('title', '')).lower()
                
                found_keywords = [kw for kw in test['expected_keywords'] if kw in full_text]
                print(f"🎯 Relevance: {len(found_keywords)}/{len(test['expected_keywords'])} keywords found")
                
                if found_keywords:
                    print(f"   Found: {', '.join(found_keywords)}")
                
            else:
                print(f"❌ Status: FAILED - {response.status_code}")
                
        except Exception as e:
            print(f"❌ Exception: {str(e)}")

if __name__ == "__main__":
    test_response_quality()
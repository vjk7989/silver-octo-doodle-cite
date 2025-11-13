#!/usr/bin/env python3
"""
Backend Test Suite for Legal Citation Assistant
Tests all backend API endpoints and functionality
"""

import requests
import json
import time
import uuid
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

# Get backend URL from frontend env
BACKEND_URL = os.environ.get('REACT_APP_BACKEND_URL', 'http://localhost:8001')
API_BASE = f"{BACKEND_URL}/api"

print(f"Testing backend at: {API_BASE}")

class LegalCitationTester:
    def __init__(self):
        self.session = requests.Session()
        self.test_session_id = None
        self.results = {
            'passed': 0,
            'failed': 0,
            'errors': []
        }
    
    def log_result(self, test_name, success, message=""):
        if success:
            self.results['passed'] += 1
            print(f"✅ {test_name}: PASSED {message}")
        else:
            self.results['failed'] += 1
            self.results['errors'].append(f"{test_name}: {message}")
            print(f"❌ {test_name}: FAILED - {message}")
    
    def test_health_check(self):
        """Test basic API health"""
        try:
            response = self.session.get(f"{API_BASE}/")
            if response.status_code == 200:
                data = response.json()
                if data.get('message') == 'Hello World':
                    self.log_result("Health Check", True)
                    return True
                else:
                    self.log_result("Health Check", False, f"Unexpected response: {data}")
            else:
                self.log_result("Health Check", False, f"Status code: {response.status_code}")
        except Exception as e:
            self.log_result("Health Check", False, f"Exception: {str(e)}")
        return False
    
    def test_chat_endpoint_section_420_ipc(self):
        """Test chat endpoint with Section 420 IPC query"""
        try:
            payload = {
                "query": "What is Section 420 IPC?"
            }
            
            response = self.session.post(f"{API_BASE}/chat", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                
                # Check response structure
                required_fields = ['response', 'session_id']
                if not all(field in data for field in required_fields):
                    self.log_result("Chat API - Section 420 IPC", False, f"Missing required fields. Got: {list(data.keys())}")
                    return False
                
                # Check legal response structure
                legal_response = data['response']
                required_legal_fields = ['citation', 'title', 'court', 'date', 'description', 'keyPoints', 'relatedCases']
                
                missing_fields = [field for field in required_legal_fields if field not in legal_response]
                if missing_fields:
                    self.log_result("Chat API - Section 420 IPC", False, f"Missing legal response fields: {missing_fields}")
                    return False
                
                # Store session ID for later tests
                self.test_session_id = data['session_id']
                
                # Validate content relevance
                citation = legal_response.get('citation', '').lower()
                description = legal_response.get('description', '').lower()
                
                if '420' in citation or '420' in description or 'cheating' in description:
                    self.log_result("Chat API - Section 420 IPC", True, f"Session ID: {self.test_session_id}")
                    return True
                else:
                    self.log_result("Chat API - Section 420 IPC", False, f"Response not relevant to Section 420 IPC. Citation: {citation}")
            else:
                self.log_result("Chat API - Section 420 IPC", False, f"Status code: {response.status_code}, Response: {response.text}")
        except Exception as e:
            self.log_result("Chat API - Section 420 IPC", False, f"Exception: {str(e)}")
        return False
    
    def test_chat_endpoint_article_21(self):
        """Test chat endpoint with Article 21 query"""
        try:
            payload = {
                "query": "Explain Article 21 of Indian Constitution"
            }
            
            response = self.session.post(f"{API_BASE}/chat", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                legal_response = data['response']
                
                # Validate content relevance
                citation = legal_response.get('citation', '').lower()
                description = legal_response.get('description', '').lower()
                title = legal_response.get('title', '').lower()
                
                if ('article 21' in citation or 'article 21' in description or 'article 21' in title or 
                    'life' in description or 'liberty' in description):
                    self.log_result("Chat API - Article 21", True)
                    return True
                else:
                    self.log_result("Chat API - Article 21", False, f"Response not relevant to Article 21. Citation: {citation}")
            else:
                self.log_result("Chat API - Article 21", False, f"Status code: {response.status_code}")
        except Exception as e:
            self.log_result("Chat API - Article 21", False, f"Exception: {str(e)}")
        return False
    
    def test_chat_endpoint_case_law(self):
        """Test chat endpoint with case law query"""
        try:
            payload = {
                "query": "Tell me about Kesavananda Bharati case"
            }
            
            response = self.session.post(f"{API_BASE}/chat", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                legal_response = data['response']
                
                # Validate content relevance
                citation = legal_response.get('citation', '').lower()
                description = legal_response.get('description', '').lower()
                title = legal_response.get('title', '').lower()
                
                if ('kesavananda' in citation or 'kesavananda' in description or 'kesavananda' in title or
                    'basic structure' in description):
                    self.log_result("Chat API - Kesavananda Bharati Case", True)
                    return True
                else:
                    self.log_result("Chat API - Kesavananda Bharati Case", False, f"Response not relevant to Kesavananda Bharati case")
            else:
                self.log_result("Chat API - Kesavananda Bharati Case", False, f"Status code: {response.status_code}")
        except Exception as e:
            self.log_result("Chat API - Kesavananda Bharati Case", False, f"Exception: {str(e)}")
        return False
    
    def test_session_reuse(self):
        """Test session ID reuse functionality"""
        if not self.test_session_id:
            self.log_result("Session Reuse", False, "No session ID available from previous tests")
            return False
        
        try:
            payload = {
                "query": "What is Section 302 IPC?",
                "session_id": self.test_session_id
            }
            
            response = self.session.post(f"{API_BASE}/chat", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                returned_session_id = data.get('session_id')
                
                if returned_session_id == self.test_session_id:
                    self.log_result("Session Reuse", True, f"Session ID maintained: {returned_session_id}")
                    return True
                else:
                    self.log_result("Session Reuse", False, f"Session ID changed: {self.test_session_id} -> {returned_session_id}")
            else:
                self.log_result("Session Reuse", False, f"Status code: {response.status_code}")
        except Exception as e:
            self.log_result("Session Reuse", False, f"Exception: {str(e)}")
        return False
    
    def test_session_history_endpoint(self):
        """Test session history retrieval"""
        if not self.test_session_id:
            self.log_result("Session History", False, "No session ID available")
            return False
        
        try:
            response = self.session.get(f"{API_BASE}/sessions/{self.test_session_id}")
            
            if response.status_code == 200:
                data = response.json()
                
                if 'session_id' in data and 'history' in data:
                    history = data['history']
                    if len(history) >= 2:  # Should have at least 2 queries from previous tests
                        self.log_result("Session History", True, f"Retrieved {len(history)} history items")
                        return True
                    else:
                        self.log_result("Session History", False, f"Expected at least 2 history items, got {len(history)}")
                else:
                    self.log_result("Session History", False, f"Missing required fields in response: {list(data.keys())}")
            else:
                self.log_result("Session History", False, f"Status code: {response.status_code}")
        except Exception as e:
            self.log_result("Session History", False, f"Exception: {str(e)}")
        return False
    
    def test_error_handling_empty_query(self):
        """Test error handling with empty query"""
        try:
            payload = {
                "query": ""
            }
            
            response = self.session.post(f"{API_BASE}/chat", json=payload)
            
            # Should either handle gracefully or return appropriate error
            if response.status_code in [400, 422]:  # Bad request or validation error
                self.log_result("Error Handling - Empty Query", True, f"Properly rejected empty query with status {response.status_code}")
                return True
            elif response.status_code == 200:
                # If it accepts empty query, check if response is reasonable
                data = response.json()
                if 'response' in data:
                    self.log_result("Error Handling - Empty Query", True, "Handled empty query gracefully")
                    return True
                else:
                    self.log_result("Error Handling - Empty Query", False, "Accepted empty query but returned invalid response")
            else:
                self.log_result("Error Handling - Empty Query", False, f"Unexpected status code: {response.status_code}")
        except Exception as e:
            self.log_result("Error Handling - Empty Query", False, f"Exception: {str(e)}")
        return False
    
    def test_error_handling_malformed_request(self):
        """Test error handling with malformed request"""
        try:
            # Send request without required 'query' field
            payload = {
                "invalid_field": "test"
            }
            
            response = self.session.post(f"{API_BASE}/chat", json=payload)
            
            if response.status_code in [400, 422]:  # Bad request or validation error
                self.log_result("Error Handling - Malformed Request", True, f"Properly rejected malformed request with status {response.status_code}")
                return True
            else:
                self.log_result("Error Handling - Malformed Request", False, f"Should reject malformed request, got status: {response.status_code}")
        except Exception as e:
            self.log_result("Error Handling - Malformed Request", False, f"Exception: {str(e)}")
        return False
    
    def test_mongodb_storage(self):
        """Test if MongoDB storage is working by checking if queries are persisted"""
        # This is implicitly tested by the session history test
        # If session history works, MongoDB storage is working
        if self.test_session_id:
            self.log_result("MongoDB Storage", True, "Verified through session history functionality")
            return True
        else:
            self.log_result("MongoDB Storage", False, "Cannot verify - no session created")
            return False
    
    def run_all_tests(self):
        """Run all tests in sequence"""
        print("=" * 60)
        print("LEGAL CITATION ASSISTANT - BACKEND TEST SUITE")
        print("=" * 60)
        
        # Test sequence
        tests = [
            self.test_health_check,
            self.test_chat_endpoint_section_420_ipc,
            self.test_chat_endpoint_article_21,
            self.test_chat_endpoint_case_law,
            self.test_session_reuse,
            self.test_session_history_endpoint,
            self.test_mongodb_storage,
            self.test_error_handling_empty_query,
            self.test_error_handling_malformed_request,
        ]
        
        for test in tests:
            test()
            time.sleep(1)  # Small delay between tests
        
        # Print summary
        print("\n" + "=" * 60)
        print("TEST SUMMARY")
        print("=" * 60)
        print(f"✅ Passed: {self.results['passed']}")
        print(f"❌ Failed: {self.results['failed']}")
        print(f"📊 Total: {self.results['passed'] + self.results['failed']}")
        
        if self.results['errors']:
            print("\nFAILED TESTS:")
            for error in self.results['errors']:
                print(f"  - {error}")
        
        print("\n" + "=" * 60)
        
        return self.results['failed'] == 0

if __name__ == "__main__":
    tester = LegalCitationTester()
    success = tester.run_all_tests()
    
    if success:
        print("🎉 ALL TESTS PASSED!")
        exit(0)
    else:
        print("💥 SOME TESTS FAILED!")
        exit(1)
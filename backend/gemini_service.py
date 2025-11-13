import google.generativeai as genai
import os
import json
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class GeminiService:
    def __init__(self):
        api_key = os.environ.get('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-flash-latest')
        
    def get_legal_citation(self, query: str) -> Dict[str, Any]:
        """
        Query Gemini for Indian legal citations and return structured data.
        """
        try:
            # Enhanced prompt for Indian law citations
            prompt = f"""You are an expert legal research assistant specializing in Indian law. 
Provide detailed information about the following legal query related to Indian law.

Query: {query}

Provide your response in the following JSON format:
{{
  "citation": "Official legal citation (e.g., 'Section 420, Indian Penal Code, 1860' or 'Article 21, Constitution of India')",
  "title": "Brief title or heading of the provision",
  "court": "Court/Authority (e.g., 'Supreme Court of India', 'Legislative', 'Constitutional Provision', 'High Court')",
  "date": "Date in YYYY-MM-DD format (enactment date or judgment date)",
  "description": "Detailed explanation of the provision, section, or case law. Include the full text if it's a statutory provision.",
  "keyPoints": [
    "Key point 1: Important aspect or implication",
    "Key point 2: Punishment/remedy/procedure details",
    "Key point 3: Relevant procedural information",
    "Key point 4: Any important notes or conditions"
  ],
  "relatedCases": [
    "Case Name v. Case Name (Year) - Brief relevance",
    "Another Case v. Respondent (Year) - Brief relevance"
  ]
}}

Important:
- If the query is about a statutory provision (IPC, CrPC, CPC, Constitution, etc.), provide the exact text of that provision
- Include landmark Supreme Court or High Court cases that have interpreted this provision
- Provide accurate dates (enactment for statutes, judgment for cases)
- Include practical implications and procedural details
- If it's a case law query, provide case citation, court, judges, date, facts, and ratio decidendi
- Ensure all information is accurate and relevant to Indian law only

Return only the JSON object, no additional text."""

            response = self.model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Try to extract JSON from response
            # Sometimes the model wraps JSON in markdown code blocks
            if response_text.startswith('```json'):
                response_text = response_text[7:]  # Remove ```json
            if response_text.startswith('```'):
                response_text = response_text[3:]  # Remove ```
            if response_text.endswith('```'):
                response_text = response_text[:-3]  # Remove trailing ```
            
            response_text = response_text.strip()
            
            # Parse JSON response
            try:
                parsed_data = json.loads(response_text)
                return parsed_data
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse JSON response: {e}")
                logger.error(f"Response text: {response_text}")
                # Return a fallback response
                return {
                    "citation": "Legal Information",
                    "title": "Response from Legal Assistant",
                    "court": "Information",
                    "date": "2024-01-01",
                    "description": response_text,
                    "keyPoints": [],
                    "relatedCases": []
                }
                
        except Exception as e:
            logger.error(f"Error querying Gemini: {e}")
            raise

# Lazy initialization - will be created when first accessed
_gemini_service_instance = None

def get_gemini_service():
    global _gemini_service_instance
    if _gemini_service_instance is None:
        _gemini_service_instance = GeminiService()
    return _gemini_service_instance
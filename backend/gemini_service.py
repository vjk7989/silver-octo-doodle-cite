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
        Query Gemini for Indian legal citations and return structured data with multiple citations.
        Strictly only answers law-related queries.
        """
        try:
            # Enhanced prompt for Indian law citations with multiple results and strict filtering
            prompt = f"""You are an expert legal research assistant specializing EXCLUSIVELY in Indian law. 

CRITICAL INSTRUCTION: You MUST ONLY respond to queries related to Indian law, legal provisions, case law, constitutional matters, statutes, or legal procedures. If the query is NOT related to Indian law, legal matters, or jurisprudence, you MUST respond with the following JSON:
{{
  "mainResponse": "I apologize, but I can only assist with queries related to Indian law, legal provisions, case law, and constitutional matters. Please ask about Indian legal topics such as IPC sections, constitutional articles, case law, legal procedures, or any other Indian legal matter.",
  "citations": [],
  "keyPoints": ["This assistant is specialized for Indian law queries only", "Please ask about legal provisions, case law, statutes, or legal procedures", "Examples: IPC sections, constitutional articles, landmark judgments, legal doctrines"]
}}

Query: {query}

If the query IS related to Indian law, provide your response in the following JSON format with AT LEAST 3 RELEVANT CITATIONS:
{{
  "mainResponse": "A brief summary answer to the query (2-3 sentences)",
  "citations": [
    {{
      "citation": "Official legal citation",
      "title": "Brief title or heading",
      "court": "Court/Authority name",
      "date": "YYYY-MM-DD",
      "description": "Detailed explanation of this citation",
      "relevance": "Why this citation is relevant to the query",
      "judges": "Names of judges (for case law)",
      "parties": "Petitioner v. Respondent (for case law)",
      "facts": "Brief facts of the case (for case law)",
      "ratio": "Ratio decidendi - legal principle established (for case law)",
      "outcome": "Court's decision/judgment (for case law)"
    }},
    {{
      "citation": "Second citation",
      "title": "Title",
      "court": "Court name",
      "date": "YYYY-MM-DD",
      "description": "Explanation",
      "relevance": "Relevance",
      "judges": "Judge names if applicable",
      "parties": "Parties if case law",
      "facts": "Facts if case law",
      "ratio": "Legal principle",
      "outcome": "Decision"
    }},
    {{
      "citation": "Third citation",
      "title": "Title",
      "court": "Court name",
      "date": "YYYY-MM-DD",
      "description": "Explanation",
      "relevance": "Relevance",
      "judges": "Judge names if applicable",
      "parties": "Parties if case law",
      "facts": "Facts if case law",
      "ratio": "Legal principle",
      "outcome": "Decision"
    }}
  ],
  "keyPoints": [
    "Key point 1 about the overall topic",
    "Key point 2 with practical implications",
    "Key point 3 with procedural details"
  ]
}}

CRITICAL REQUIREMENTS:
- Include AT LEAST 3 citations (can be more if relevant)
- For statutory provisions: Include the main section + related sections + landmark cases
- For case law queries: Include COMPLETE CASE DETAILS with:
  * Full case name (parties)
  * Bench composition (judges names)
  * Complete facts of the case
  * Ratio decidendi (legal principle established)
  * Holding/outcome
  * Related precedents and subsequent cases
- For constitutional queries: Include the article + related articles + landmark interpretations
- Prioritize RECENT and MOST RELEVANT citations
- Include mix of: primary legal sources (statutes/constitution), case law, and recent interpretations
- Dates should be actual dates (for statutes: enactment date, for cases: judgment date)
- Ensure all citations are accurate and from Indian law only
- Each citation must have clear relevance to the query
- For case law, include judges, parties, facts, ratio, and outcome fields
- For statutory provisions, these fields can be "N/A" or omitted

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
                # Return a fallback response with multiple citations
                return {
                    "mainResponse": "Unable to parse structured response. Here is the information received:",
                    "citations": [
                        {
                            "citation": "Legal Information",
                            "title": "Response from Legal Assistant",
                            "court": "Information",
                            "date": "2024-01-01",
                            "description": response_text[:500],
                            "relevance": "Direct response to query"
                        }
                    ],
                    "keyPoints": []
                }
                
        except Exception as e:
            logger.error(f"Error querying Gemini: {e}")
            raise
    
    def summarize_legal_content(self, content: str) -> Dict[str, Any]:
        """
        Summarize legal content (case law, statutes, judgments).
        """
        try:
            prompt = f"""You are an expert legal research assistant. Summarize the following legal content in a clear, concise manner suitable for lawyers.

Legal Content to Summarize:
{content}

Provide your response in the following JSON format:
{{
  "summary": "A concise 2-3 paragraph summary of the main legal points",
  "keyTakeaways": [
    "Key takeaway 1",
    "Key takeaway 2",
    "Key takeaway 3"
  ],
  "legalPrinciples": [
    "Main legal principle 1",
    "Main legal principle 2"
  ]
}}

Return only the JSON object, no additional text."""

            response = self.model.generate_content(prompt)
            response_text = response.text.strip()
            
            # Clean markdown code blocks
            if response_text.startswith('```json'):
                response_text = response_text[7:]
            if response_text.startswith('```'):
                response_text = response_text[3:]
            if response_text.endswith('```'):
                response_text = response_text[:-3]
            
            response_text = response_text.strip()
            
            try:
                parsed_data = json.loads(response_text)
                return parsed_data
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse summary JSON: {e}")
                return {
                    "summary": response_text,
                    "keyTakeaways": [],
                    "legalPrinciples": []
                }
                
        except Exception as e:
            logger.error(f"Error summarizing content: {e}")
            raise

# Lazy initialization - will be created when first accessed
_gemini_service_instance = None

def get_gemini_service():
    global _gemini_service_instance
    if _gemini_service_instance is None:
        _gemini_service_instance = GeminiService()
    return _gemini_service_instance
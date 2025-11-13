# API Contracts & Integration Plan

## Current Mock Implementation
- **File**: `/app/frontend/src/mock.js`
- **Mock Data**: Static legal citation responses for Section 420 IPC, Article 21, and default responses
- **Mock Function**: `getMockResponse(query)` - returns structured legal data

## Backend API Contracts

### 1. Chat/Legal Query Endpoint
**Endpoint**: `POST /api/chat`

**Request Body**:
```json
{
  "query": "string",
  "session_id": "string (optional)"
}
```

**Response**:
```json
{
  "response": {
    "citation": "string",
    "title": "string",
    "court": "string",
    "date": "string (ISO format)",
    "description": "string",
    "keyPoints": ["string"],
    "relatedCases": ["string"]
  },
  "session_id": "string"
}
```

### 2. Session History Endpoint (Future)
**Endpoint**: `GET /api/sessions/{session_id}`

## Backend Implementation

### Technology Stack
- FastAPI (Python)
- Google Generative AI (Gemini)
- MongoDB for chat history storage

### Key Components

1. **Gemini Integration** (`/app/backend/gemini_service.py`)
   - Initialize Gemini client with API key from .env
   - Format prompts for India law citation queries
   - Parse Gemini responses into structured format
   - Handle API errors and rate limits

2. **API Endpoints** (`/app/backend/server.py`)
   - POST /api/chat - Main chat endpoint
   - Session management for conversation context
   - Error handling and validation

3. **Database Models** (`/app/backend/models.py`)
   - ChatSession model (session_id, user queries, responses, timestamps)
   - Store conversation history

### Gemini Prompt Strategy
- System prompt: "You are a legal research assistant specializing in Indian law..."
- User query enhancement: Add context about citation format requirements
- Response parsing: Extract structured data (citation, title, court, date, description, key points, related cases)

## Frontend Integration Changes

### Files to Update
1. **`/app/frontend/src/components/ChatInterface.jsx`**
   - Replace `getMockResponse()` with API call to `/api/chat`
   - Use axios to POST user query
   - Handle API errors with user-friendly messages
   - Add session_id management

### Changes Required
```javascript
// Replace mock call
const mockData = getMockResponse(input);

// With API call
const response = await axios.post(`${API}/chat`, {
  query: input.trim(),
  session_id: sessionId
});
const assistantMessage = {
  role: 'assistant',
  content: response.data.response,
  timestamp: new Date()
};
```

## Environment Variables
- `GEMINI_API_KEY`: Google Gemini API key (already provided by user)
- Store in `/app/backend/.env`

## Implementation Steps
1. Install google-generativeai package
2. Create gemini_service.py with API integration
3. Update server.py with chat endpoint
4. Add MongoDB models for chat history
5. Update frontend ChatInterface.jsx to call backend API
6. Test integration with real queries

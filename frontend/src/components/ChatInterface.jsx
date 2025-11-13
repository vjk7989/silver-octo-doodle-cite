import React, { useState, useRef, useEffect } from 'react';
import { Send, Scale, Loader2 } from 'lucide-react';
import { Button } from './ui/button';
import { Textarea } from './ui/textarea';
import { ScrollArea } from './ui/scroll-area';
import { Card } from './ui/card';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const ChatInterface = () => {
  const [messages, setMessages] = useState([{
    role: 'assistant',
    content: 'Hello! I\'m your legal research assistant for India law. Ask me about any legal provisions, case citations, or sections from IPC, CrPC, Constitution, or other Indian statutes.',
    timestamp: new Date()
  }]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState(null);
  const [error, setError] = useState(null);
  const scrollRef = useRef(null);
  const textareaRef = useRef(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMessage = {
      role: 'user',
      content: input.trim(),
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    const queryText = input.trim();
    setInput('');
    setIsLoading(true);
    setError(null);

    try {
      // Call backend API
      const response = await axios.post(`${API}/chat`, {
        query: queryText,
        session_id: sessionId
      });

      // Update session ID if this is the first message
      if (!sessionId && response.data.session_id) {
        setSessionId(response.data.session_id);
      }

      const assistantMessage = {
        role: 'assistant',
        content: response.data.response,
        timestamp: new Date()
      };
      setMessages(prev => [...prev, assistantMessage]);
      
    } catch (err) {
      console.error('Error fetching legal citation:', err);
      setError('Failed to get response. Please try again.');
      
      // Add error message to chat
      const errorMessage = {
        role: 'assistant',
        content: {
          citation: 'Error',
          title: 'Unable to Process Request',
          court: 'System',
          date: new Date().toISOString().split('T')[0],
          description: 'Sorry, I encountered an error processing your request. Please try again or rephrase your query.',
          keyPoints: ['Check your internet connection', 'Try rephrasing your query', 'Contact support if the issue persists'],
          relatedCases: []
        },
        timestamp: new Date()
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-white">
      {/* Header */}
      <div className="border-b border-orange-200 bg-white shadow-sm">
        <div className="max-w-4xl mx-auto px-4 py-4 flex items-center gap-3">
          <div className="p-2 bg-gradient-to-br from-orange-400 to-amber-500 rounded-lg">
            <Scale className="h-6 w-6 text-white" />
          </div>
          <div>
            <h1 className="text-xl font-semibold text-gray-900">Legal Citation Assistant</h1>
            <p className="text-sm text-gray-500">India Law Research Tool</p>
          </div>
        </div>
      </div>

      {/* Chat Area */}
      <ScrollArea className="flex-1" ref={scrollRef}>
        <div className="max-w-4xl mx-auto px-4 py-6 space-y-6">
          {messages.map((message, index) => (
            <div
              key={index}
              className={`flex gap-4 ${
                message.role === 'user' ? 'justify-end' : 'justify-start'
              }`}
            >
              {message.role === 'assistant' && (
                <div className="flex-shrink-0 mt-1">
                  <div className="w-8 h-8 rounded-full bg-gradient-to-br from-orange-400 to-amber-500 flex items-center justify-center">
                    <Scale className="h-4 w-4 text-white" />
                  </div>
                </div>
              )}
              
              <div
                className={`max-w-[85%] ${
                  message.role === 'user'
                    ? 'bg-gradient-to-br from-orange-400 to-amber-500 text-white rounded-2xl rounded-tr-sm px-4 py-3'
                    : 'bg-gray-50 rounded-2xl rounded-tl-sm px-4 py-3 border border-orange-100'
                }`}
              >
                {message.role === 'user' ? (
                  <p className="text-sm leading-relaxed">{message.content}</p>
                ) : (
                  <LegalResponse data={message.content} />
                )}
              </div>

              {message.role === 'user' && (
                <div className="flex-shrink-0 mt-1">
                  <div className="w-8 h-8 rounded-full bg-gray-300 flex items-center justify-center">
                    <span className="text-xs font-medium text-gray-700">You</span>
                  </div>
                </div>
              )}
            </div>
          ))}
          
          {isLoading && (
            <div className="flex gap-4 justify-start">
              <div className="flex-shrink-0 mt-1">
                <div className="w-8 h-8 rounded-full bg-gradient-to-br from-orange-400 to-amber-500 flex items-center justify-center">
                  <Scale className="h-4 w-4 text-white" />
                </div>
              </div>
              <div className="bg-gray-50 rounded-2xl rounded-tl-sm px-4 py-3 border border-orange-100">
                <Loader2 className="h-5 w-5 animate-spin text-orange-500" />
              </div>
            </div>
          )}
        </div>
      </ScrollArea>

      {/* Input Area */}
      <div className="border-t border-orange-200 bg-white shadow-lg">
        <div className="max-w-4xl mx-auto px-4 py-4">
          <form onSubmit={handleSubmit} className="relative">
            <Textarea
              ref={textareaRef}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Ask about legal provisions, case law, or citations..."
              className="min-h-[60px] max-h-[200px] pr-12 resize-none border-orange-200 focus-visible:ring-orange-400 focus-visible:border-orange-400"
              disabled={isLoading}
            />
            <Button
              type="submit"
              size="icon"
              disabled={!input.trim() || isLoading}
              className="absolute right-2 bottom-2 bg-gradient-to-br from-orange-400 to-amber-500 hover:from-orange-500 hover:to-amber-600 text-white transition-all duration-200"
            >
              <Send className="h-4 w-4" />
            </Button>
          </form>
          <p className="text-xs text-gray-400 mt-2 text-center">
            Press Enter to send, Shift + Enter for new line
          </p>
        </div>
      </div>
    </div>
  );
};

const LegalResponse = ({ data }) => {
  if (typeof data === 'string') {
    return <p className="text-sm leading-relaxed text-gray-700">{data}</p>;
  }

  // Handle old format for backward compatibility
  if (data.citation && !data.citations) {
    return (
      <div className="space-y-4">
        <div className="space-y-1">
          <h3 className="font-semibold text-lg text-gray-900">{data.citation}</h3>
          <p className="text-base font-medium text-orange-600">{data.title}</p>
        </div>
        <div className="flex flex-wrap gap-4 text-sm">
          <div className="flex items-center gap-1">
            <span className="font-medium text-gray-700">Court:</span>
            <span className="text-gray-600">{data.court}</span>
          </div>
          <div className="flex items-center gap-1">
            <span className="font-medium text-gray-700">Date:</span>
            <span className="text-gray-600">{new Date(data.date).toLocaleDateString('en-IN', { year: 'numeric', month: 'long', day: 'numeric' })}</span>
          </div>
        </div>
        <Card className="p-4 bg-white border-orange-100">
          <p className="text-sm leading-relaxed text-gray-700">{data.description}</p>
        </Card>
      </div>
    );
  }

  // New format with multiple citations in table
  return (
    <div className="space-y-5">
      {/* Main Response Summary */}
      {data.mainResponse && (
        <div className="p-4 bg-gradient-to-r from-orange-50 to-amber-50 rounded-lg border border-orange-200">
          <p className="text-sm leading-relaxed text-gray-800 font-medium">{data.mainResponse}</p>
        </div>
      )}

      {/* Citations Table */}
      {data.citations && data.citations.length > 0 && (
        <div className="space-y-3">
          <h4 className="font-semibold text-gray-900 text-base flex items-center gap-2">
            <span className="text-orange-500">📚</span>
            Relevant Citations ({data.citations.length})
          </h4>
          
          <div className="overflow-x-auto border border-orange-200 rounded-lg">
            <table className="w-full text-sm">
              <thead>
                <tr className="bg-gradient-to-r from-orange-100 to-amber-100 border-b border-orange-200">
                  <th className="text-left p-3 font-semibold text-gray-800 w-1/6">Citation</th>
                  <th className="text-left p-3 font-semibold text-gray-800 w-1/4">Title</th>
                  <th className="text-left p-3 font-semibold text-gray-800 w-1/6">Court/Authority</th>
                  <th className="text-left p-3 font-semibold text-gray-800 w-24">Date</th>
                  <th className="text-left p-3 font-semibold text-gray-800">Relevance</th>
                </tr>
              </thead>
              <tbody>
                {data.citations.map((citation, idx) => (
                  <tr 
                    key={idx} 
                    className={`border-b border-orange-100 hover:bg-orange-50 transition-colors ${
                      idx % 2 === 0 ? 'bg-white' : 'bg-gray-50'
                    }`}
                  >
                    <td className="p-3 text-gray-700 font-medium align-top">
                      {citation.citation}
                    </td>
                    <td className="p-3 text-gray-800 align-top">
                      <div className="font-medium text-orange-700">{citation.title}</div>
                      <div className="text-xs text-gray-600 mt-1 leading-relaxed">
                        {citation.description}
                      </div>
                    </td>
                    <td className="p-3 text-gray-700 align-top">
                      {citation.court}
                    </td>
                    <td className="p-3 text-gray-600 align-top whitespace-nowrap">
                      {new Date(citation.date).toLocaleDateString('en-IN', { 
                        year: 'numeric', 
                        month: 'short', 
                        day: 'numeric' 
                      })}
                    </td>
                    <td className="p-3 text-gray-700 align-top text-xs">
                      {citation.relevance}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Key Points */}
      {data.keyPoints && data.keyPoints.length > 0 && (
        <div className="space-y-2">
          <h4 className="font-semibold text-gray-900 text-base">Key Points:</h4>
          <div className="bg-white border border-orange-200 rounded-lg p-4">
            <ul className="space-y-2">
              {data.keyPoints.map((point, idx) => (
                <li key={idx} className="flex gap-3 text-sm text-gray-700">
                  <span className="text-orange-500 font-bold text-lg leading-none">•</span>
                  <span className="flex-1 leading-relaxed">{point}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}
    </div>
  );
};

export default ChatInterface;
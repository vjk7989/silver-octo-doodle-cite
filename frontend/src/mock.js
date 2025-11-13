// Mock data for legal citations
export const mockLegalResponses = {
  "section 420 ipc": {
    citation: "Section 420, Indian Penal Code, 1860",
    title: "Cheating and dishonestly inducing delivery of property",
    court: "Legislative",
    date: "1860-10-06",
    description: "Whoever cheats and thereby dishonestly induces the person deceived to deliver any property to any person, or to make, alter or destroy the whole or any part of a valuable security, or anything which is signed or sealed, and which is capable of being converted into a valuable security, shall be punished with imprisonment of either description for a term which may extend to seven years, and shall also be liable to fine.",
    keyPoints: [
      "Punishment: Imprisonment up to 7 years and fine",
      "Cognizable offense",
      "Non-bailable offense",
      "Triable by Magistrate of the first class"
    ],
    relatedCases: [
      "State of Maharashtra v. Balakrishna Dattatraya Kumbhar (2013)",
      "K.N. Mehra v. State of Rajasthan (1957)"
    ]
  },
  "article 21": {
    citation: "Article 21, Constitution of India",
    title: "Protection of life and personal liberty",
    court: "Constitutional Provision",
    date: "1950-01-26",
    description: "No person shall be deprived of his life or personal liberty except according to procedure established by law.",
    keyPoints: [
      "Fundamental Right under Part III",
      "Right to life includes right to live with human dignity",
      "Expanded to include right to education, health, clean environment",
      "Can only be curtailed through fair, just and reasonable procedure"
    ],
    relatedCases: [
      "Maneka Gandhi v. Union of India (1978)",
      "Olga Tellis v. Bombay Municipal Corporation (1985)",
      "Francis Coralie Mullin v. The Administrator (1981)"
    ]
  },
  "default": {
    citation: "General Legal Information",
    title: "India Legal System",
    court: "Information",
    date: new Date().toISOString().split('T')[0],
    description: "India follows a common law system with a written constitution. The legal framework includes the Constitution, statutory laws, and judicial precedents. The Supreme Court is the apex court, followed by High Courts and subordinate courts.",
    keyPoints: [
      "Constitution is the supreme law of the land",
      "Independent judiciary with power of judicial review",
      "Three-tier court system: Supreme Court, High Courts, Subordinate Courts",
      "Precedents from higher courts are binding on lower courts"
    ],
    relatedCases: []
  }
};

export const getMockResponse = (query) => {
  const lowerQuery = query.toLowerCase();
  
  // Simple keyword matching
  if (lowerQuery.includes('420') || lowerQuery.includes('cheating')) {
    return mockLegalResponses['section 420 ipc'];
  }
  
  if (lowerQuery.includes('article 21') || lowerQuery.includes('life') || lowerQuery.includes('liberty')) {
    return mockLegalResponses['article 21'];
  }
  
  return mockLegalResponses['default'];
};
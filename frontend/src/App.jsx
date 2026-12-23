import { useState } from "react";

const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1";

export default function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [conversationId, setConversationId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function sendMessage(event) {
    event.preventDefault();
    const message = input.trim();
    if (!message || loading) return;
    setMessages((current) => [...current, { role: "user", content: message }]);
    setInput("");
    setLoading(true);
    setError("");
    try {
      const response = await fetch(`${API_BASE}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message, conversation_id: conversationId }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "The request failed.");
      setConversationId(data.conversation_id);
      setMessages((current) => [...current, {
        role: "assistant", content: data.answer, safety: data.safety_intervention
      }]);
    } catch (err) {
      setError(err.message || "Unable to connect to the HomeoCare API.");
    } finally {
      setLoading(false);
    }
  }

  function startNewChat() {
    setMessages([]);
    setConversationId(null);
    setError("");
  }

  return (
    <main className="shell">
      <header className="topbar">
        <div className="brand-mark">H</div>
        <div><strong>HomeoCare AI</strong><span>Health information assistant</span></div>
        <button className="new-chat" onClick={startNewChat}>New chat</button>
      </header>
      <section className="intro">
        <div className="eyebrow">EDUCATIONAL HEALTH INFORMATION</div>
        <h1>How can I help you today?</h1>
        <p>Ask general questions about homeopathy, its history, and the evidence behind health claims.</p>
      </section>
      <section className="chat" aria-live="polite">
        {messages.length === 0 && (
          <div className="empty">
            <div className="empty-icon">✳</div>
            <strong>Start a conversation</strong>
            <p>For example: “What is homeopathy, and what does scientific evidence say about it?”</p>
          </div>
        )}
        {messages.map((item, index) => (
          <article className={`message ${item.role}`} key={index}>
            <div className="role-label">{item.role === "user" ? "You" : "HomeoCare AI"}</div>
            <div className="bubble">{item.content}</div>
            {item.safety && <div className="safety-label">Safety guidance</div>}
          </article>
        ))}
        {loading && <div className="loading">HomeoCare AI is preparing a response…</div>}
      </section>
      {error && <div className="error">{error}</div>}
      <form className="composer" onSubmit={sendMessage}>
        <textarea value={input} onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a general health information question…" rows="2" maxLength="4000"
          onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); sendMessage(e); } }} />
        <button type="submit" disabled={loading || !input.trim()}>{loading ? "Sending…" : "Send"}</button>
      </form>
      <footer>
        <strong>Important:</strong> HomeoCare AI is not a medical service. It does not diagnose,
        prescribe, or recommend remedies. Do not delay professional care or change prescribed
        treatment based on chatbot responses. For emergencies in India, call 112.
      </footer>
    </main>
  );
}

import { useState } from "react";
import { api } from "../lib/api";

export default function ChatBox() {
  const [question, setQuestion] = useState("");
  const [chatHistory, setChatHistory] = useState([]);
  const [answer, setAnswer] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    if (!question.trim()) return;
    try {
      setIsLoading(true);
      const response = await api.post("/chat", {
        question,
        chat_history: chatHistory,
      });
      setAnswer(response.data.answer);
      setChatHistory([...chatHistory, { question, answer: response.data.answer }]);
      setQuestion("");
    } catch (e) {
      setError(e?.response?.data?.detail || "Failed to send message");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div>
      <h2 className="muted">Helpdesk Chat</h2>
      <div className="spacer" />
      <div className="chat">
        {chatHistory.map((c, i) => (
          <div key={i} className="chat-item">
            <div><b>Q:</b> {c.question}</div>
            <div><b>A:</b> {c.answer}</div>
          </div>
        ))}
        {!chatHistory.length && <div className="muted">No messages yet. Ask something below.</div>}
      </div>
      <div className="spacer" />
      <form onSubmit={handleSubmit} className="row">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask a question..."
        />
        <button type="submit" disabled={isLoading}>{isLoading ? "Sending..." : "Send"}</button>
      </form>
      {answer && <p><b>Latest answer:</b> {answer}</p>}
      {error && <p style={{ color: "#ff6b6b" }}>{error}</p>}
    </div>
  );
}

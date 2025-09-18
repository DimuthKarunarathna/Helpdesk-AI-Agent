import { useState } from "react";
import { api } from "../lib/api";

export default function SummaryBox() {
  const [docId, setDocId] = useState("");
  const [summary, setSummary] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSummarize = async () => {
    setError("");
    setSummary("");
    try {
      setIsLoading(true);
      const response = await api.post("/summarize", { doc_id: docId });
      setSummary(response.data.summary);
    } catch (e) {
      setError(e?.response?.data?.detail || "Failed to summarize");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div>
      <h2 className="muted">Summarize Document</h2>
      <div className="spacer" />
      <label className="label">Document ID</label>
      <input
        type="text"
        placeholder="Paste document ID from upload"
        value={docId}
        onChange={(e) => setDocId(e.target.value)}
      />
      <div className="spacer" />
      <div className="row">
        <button onClick={handleSummarize} disabled={isLoading || !docId}>
          {isLoading ? "Summarizing..." : "Summarize"}
        </button>
      </div>
      {summary && <p>{summary}</p>}
      {error && <p style={{ color: "#ff6b6b" }}>{error}</p>}
    </div>
  );
}

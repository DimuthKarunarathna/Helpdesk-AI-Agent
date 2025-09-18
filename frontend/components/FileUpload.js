import { useState } from "react";
import { apiForm } from "../lib/api";

export default function FileUpload() {
  const [file, setFile] = useState(null);
  const [sourceName, setSourceName] = useState("");
  const [docId, setDocId] = useState("");
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState("");

  const handleUpload = async () => {
    setError("");
    if (!file) return;
    const formData = new FormData();
    formData.append("file", file);
    formData.append("source_name", sourceName);
    try {
      setIsUploading(true);
      const response = await apiForm.post("/ingest", formData);
      setDocId(response.data.doc_id);
    } catch (e) {
      setError(e?.response?.data?.detail || "Upload failed");
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div>
      <h2 className="muted">Upload Document</h2>
      <div className="spacer" />
      <label className="label">Choose file</label>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <div className="spacer" />
      <label className="label">Source name</label>
      <input
        type="text"
        placeholder="E.g. Knowledge Base"
        value={sourceName}
        onChange={(e) => setSourceName(e.target.value)}
      />
      <div className="spacer" />
      <div className="row">
        <button onClick={handleUpload} disabled={isUploading}>
          {isUploading ? "Uploading..." : "Upload"}
        </button>
      </div>
      {docId && <p className="muted">Document ID: {docId}</p>}
      {error && <p style={{ color: "#ff6b6b" }}>{error}</p>}
    </div>
  );
}

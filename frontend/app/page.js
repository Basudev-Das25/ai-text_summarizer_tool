"use client";

import { useState } from "react";
import axios from "axios";

export default function Home() {
  const [text, setText] = useState("");
  const [file, setFile] = useState(null);
  const [model, setModel] = useState("auto");
  const [preference, setPreference] = useState("balanced");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setLoading(true);

    const formData = new FormData();
    formData.append("text", text);
    formData.append("model", model);
    formData.append("preference", preference);

    if (file) {
      formData.append("file", file);
    }

    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/summarize",
        formData
      );

      setResult(res.data);
    } catch (err) {
      console.error(err);
      alert("Error processing request");
    }

    setLoading(false);
  };

  // Copy summary to clipboard
  const copyToClipboard = () => {
    navigator.clipboard.writeText(result.summary);
    alert("Copied to clipboard!");
  };

  //Download summary
  const downloadSummary = () => {
    const blob = new Blob([result.summary], { type: "text/plain" });
    const url = URL.createObjectURL(blob);

    const a = document.createElement("a");
    a.href = url;
    a.download = "summary.txt";
    a.click();
  };

  //Clear all inputs
  const clearAll = () => {
    setText("");
    setFile(null);
    setResult(null);
  };

  return (
    <div className="container">
      <h1 className="title">
        AI Text Summarizer
        <span style={{ fontSize: "14px", color: "#94a3b8", marginLeft: "10px" }}>
          Smart • Fast • Multi-Model
        </span>
      </h1>

      <textarea
        className="textarea"
        rows="6"
        placeholder="Paste text here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <input
        type="file"
        accept=".pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />
      {file && (
        <p style={{ fontSize: "13px", color: "#94a3b8" }}>
          Selected: {file.name}
        </p>
      )}

      <div style={{ marginTop: "15px" }}>
        <label>Model:</label><br />
        <select
          className="select"
          value={model}
          onChange={(e) => setModel(e.target.value)}
        >
          <option value="auto">Auto</option>
          <option value="bart">BART</option>
          <option value="t5">T5</option>
        </select>
      </div>

      <div style={{ marginTop: "10px" }}>
        <label>Preference:</label><br />
        <select
          className="select"
          value={preference}
          onChange={(e) => setPreference(e.target.value)}
        >
          <option value="balanced">Balanced</option>
          <option value="speed">Speed</option>
          <option value="quality">Quality</option>
        </select>
      </div>

      <p style={{ marginTop: "15px", fontSize: "14px", color: "#94a3b8" }}>
        Speed → Faster, less detailed<br />
        Quality → Slower, more accurate<br />
        Balanced → Optimized mix
      </p>

      <button className="button button-primary" onClick={handleSubmit} disabled={loading}>
        {loading ? "Processing..." : "Summarize"}
      </button>
      <button className="button button-secondary" onClick={clearAll}>
        Clear
      </button>
      {loading && (
        <div className="fade-in">
          <div className="spinner"></div>
          <p style={{ textAlign: "center", color: "#94a3b8" }}>
            Processing your document... This may take a few seconds
          </p>
        </div>
      )}

      <hr style={{
        marginTop: "25px",
        border: "0.5px solid #334155"
      }} />


      {result && (
        <div className="card fade-in">
          <h3>Summary</h3>

          <p className="summary">{result.summary}</p>

          <div style={{ marginTop: "15px" }}>
            <button className="button button-primary" onClick={copyToClipboard}>
              Copy
            </button>

            <button
              className="button button-secondary"
              onClick={downloadSummary}
            >
              Download
            </button>
          </div>

          <div className="meta">
            <p>Model Used: {result.model_used}</p>
            <p>Time: {result.processing_time}s</p>
          </div>
        </div>
      )}
    </div>
  );
}
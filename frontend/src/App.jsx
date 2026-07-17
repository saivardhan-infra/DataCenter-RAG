import { useState } from 'react';

function App() {
  const [file, setFile] = useState(null);
  const [uploadStatus, setUploadStatus] = useState('');
  const [question, setQuestion] = useState('');
  const [answer, setAnswer] = useState('');
  const [loading, setLoading] = useState(false);

  const uploadDocument = async () => {
    if (!file) {
      setUploadStatus('Please choose a file first.');
      return;
    }

    const formData = new FormData();
    formData.append('file', file);

    setLoading(true);
    setUploadStatus('Uploading...');

    try {
      const response = await fetch('http://127.0.0.1:8001/upload', {
        method: 'POST',
        body: formData,
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Upload failed');
      setUploadStatus(`Uploaded ${data.filename}`);
    } catch (error) {
      setUploadStatus(error.message);
    } finally {
      setLoading(false);
    }
  };

  const askQuestion = async () => {
    if (!question.trim()) {
      setAnswer('Please enter a question.');
      return;
    }

    setLoading(true);
    setAnswer('Generating answer...');

    try {
      const response = await fetch('http://127.0.0.1:8001/ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Request failed');
      setAnswer(data.answer);
    } catch (error) {
      setAnswer(error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-shell">
      <h1>Data Center RAG Assistant</h1>
      <p>Upload documents and ask questions about them.</p>

      <div className="card">
        <label htmlFor="file">Upload document</label>
        <input id="file" type="file" onChange={(event) => setFile(event.target.files?.[0] || null)} />
        <button onClick={uploadDocument} disabled={loading}>Upload</button>
        <div className="status">{uploadStatus}</div>
      </div>

      <div className="card">
        <label htmlFor="question">Ask a question</label>
        <textarea
          id="question"
          rows="4"
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder="Example: How do I fix CrashLoopBackOff?"
        />
        <button onClick={askQuestion} disabled={loading}>Ask</button>
        <div className="answer">{answer}</div>
      </div>
    </div>
  );
}

export default App;

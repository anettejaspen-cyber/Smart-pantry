import React, { useState } from 'react';

function UploadReceipt() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [items, setItems] = useState([]);

  const handleUpload = async () => {
    if (!file) return;
    setLoading(true);
    const formData = new FormData();
    formData.append('file', file);

    const res = await fetch('http://localhost:8000/api/process-receipt', {
      method: 'POST',
      body: formData
    });
    const data = await res.json();
    setItems(data.items);
    setLoading(false);
  };

  return (
    <div>
      <h2>📸 Scan Receipt</h2>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} accept="image/*" />
      <button onClick={handleUpload} disabled={loading}>
        {loading ? 'Processing AI...' : 'Upload & Sync'}
      </button>
      <ul>
        {items.map((item, i) => (
          <li key={i}>{item.name} (x{item.quantity}) - Expires {new Date(item.estimated_expiry).toDateString()}</li>
        ))}
      </ul>
    </div>
  );
}
export default UploadReceipt;
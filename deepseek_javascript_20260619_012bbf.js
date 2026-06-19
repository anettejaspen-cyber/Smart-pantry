import React from 'react';
import UploadReceipt from './UploadReceipt';
import PantryList from './PantryList'; // simple fetch /api/pantry

function App() {
  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif' }}>
      <h1>🥗 Smart Meal Sync</h1>
      <UploadReceipt />
      <hr />
      <PantryList /> 
    </div>
  );
}
export default App;
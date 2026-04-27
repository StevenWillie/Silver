import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

const API_URL = 'http://localhost:5000/api';

function App() {
  const [file, setFile] = useState(null);
  const [training, setTraining] = useState(false);
  const [modelInfo, setModelInfo] = useState(null);
  const [predictionInput, setPredictionInput] = useState({});
  const [prediction, setPrediction] = useState(null);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleTrainModel = async () => {
    if (!file) {
      alert('Silakan pilih file dataset terlebih dahulu');
      return;
    }

    setTraining(true);
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await axios.post(`${API_URL}/train`, formData);
      setModelInfo(response.data);
      alert('Model berhasil dilatih!');
    } catch (error) {
      alert('Error: ' + (error.response?.data?.error || error.message));
    } finally {
      setTraining(false);
    }
  };

  const handlePredict = async () => {
    try {
      const response = await axios.post(`${API_URL}/predict`, predictionInput);
      setPrediction(response.data.predicted_price);
    } catch (error) {
      alert('Error: ' + (error.response?.data?.error || error.message));
    }
  };

  const handleInputChange = (feature, value) => {
    setPredictionInput({ ...predictionInput, [feature]: parseFloat(value) });
  };

  return (
    <div className="App">
      <div className="container">
        <h1>🪙 Prediksi Harga Silver</h1>
        
        <div className="card">
          <h2>1. Latih Model</h2>
          <p>Upload dataset CSV dengan kolom 'price' sebagai target</p>
          <input type="file" accept=".csv" onChange={handleFileChange} />
          <button onClick={handleTrainModel} disabled={training}>
            {training ? 'Melatih Model...' : 'Latih Model'}
          </button>
          
          {modelInfo && (
            <div className="info">
              <p>✅ Model berhasil dilatih!</p>
              <p>Akurasi: {(modelInfo.accuracy * 100).toFixed(2)}%</p>
              <p>Fitur: {modelInfo.features.join(', ')}</p>
            </div>
          )}
        </div>

        <div className="card">
          <h2>2. Prediksi Harga</h2>
          {modelInfo ? (
            <>
              {modelInfo.features.map((feature) => (
                <div key={feature} className="input-group">
                  <label>{feature}:</label>
                  <input
                    type="number"
                    step="any"
                    onChange={(e) => handleInputChange(feature, e.target.value)}
                  />
                </div>
              ))}
              <button onClick={handlePredict}>Prediksi</button>
              
              {prediction !== null && (
                <div className="prediction-result">
                  <h3>Hasil Prediksi</h3>
                  <p className="price">${prediction.toFixed(2)}</p>
                </div>
              )}
            </>
          ) : (
            <p>Silakan latih model terlebih dahulu</p>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;

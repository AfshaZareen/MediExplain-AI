// frontend/src/components/ReportUpload.jsx
import React, { useState } from 'react';
import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

function ReportUpload() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [patientInfo, setPatientInfo] = useState({
    age: '',
    gender: 'male',
    language: 'en'
  });

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setError(null);
  };

  const handleInputChange = (e) => {
    setPatientInfo({
      ...patientInfo,
      [e.target.name]: e.target.value
    });
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      // Step 1: Upload file
      const formData = new FormData();
      formData.append('file', file);
      
      const uploadResponse = await axios.post(
        `${API_BASE_URL}/upload/report`,
        formData,
        {
          headers: {
            'Content-Type': 'multipart/form-data'
          }
        }
      );

      const { report_id, file_path } = uploadResponse.data;

      // Step 2: Process report
      const processResponse = await axios.post(
        `${API_BASE_URL}/process/report/${report_id}`,
        null,
        {
          params: {
            file_path: file_path,
            patient_age: patientInfo.age || null,
            patient_gender: patientInfo.gender,
            language: patientInfo.language
          }
        }
      );

      setResult(processResponse.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Error processing report');
      console.error('Upload error:', err);
    } finally {
      setLoading(false);
    }
  };

  const getRiskColor = (riskLevel) => {
    switch(riskLevel) {
      case 'HIGH': return 'text-red-600 bg-red-100';
      case 'MEDIUM': return 'text-yellow-600 bg-yellow-100';
      case 'LOW': return 'text-green-600 bg-green-100';
      default: return 'text-gray-600 bg-gray-100';
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-indigo-900 mb-2">
            🏥 MediExplain AI
          </h1>
          <p className="text-gray-600">
            Understand your medical reports in simple language
          </p>
        </div>

        {/* Upload Card */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-6">
          <h2 className="text-2xl font-semibold mb-4 text-gray-800">
            Upload Your Medical Report
          </h2>

          {/* Patient Info */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Age (optional)
              </label>
              <input
                type="number"
                name="age"
                value={patientInfo.age}
                onChange={handleInputChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
                placeholder="Your age"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Gender
              </label>
              <select
                name="gender"
                value={patientInfo.gender}
                onChange={handleInputChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
              >
                <option value="male">Male</option>
                <option value="female">Female</option>
                <option value="other">Other</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Language
              </label>
              <select
                name="language"
                value={patientInfo.language}
                onChange={handleInputChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
              >
                <option value="en">English</option>
                <option value="hi">Hindi</option>
                <option value="bn">Bengali</option>
                <option value="ta">Tamil</option>
                <option value="te">Telugu</option>
                <option value="mr">Marathi</option>
              </select>
            </div>
          </div>

          {/* File Upload */}
          <div className="mb-6">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Upload Report (PDF, JPG, PNG)
            </label>
            <input
              type="file"
              accept=".pdf,.jpg,.jpeg,.png"
              onChange={handleFileChange}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
            />
            {file && (
              <p className="mt-2 text-sm text-gray-600">
                Selected: {file.name}
              </p>
            )}
          </div>

          {/* Upload Button */}
          <button
            onClick={handleUpload}
            disabled={loading}
            className={`w-full py-3 px-6 rounded-lg font-semibold text-white transition-all ${
              loading
                ? 'bg-gray-400 cursor-not-allowed'
                : 'bg-indigo-600 hover:bg-indigo-700 active:scale-95'
            }`}
          >
            {loading ? (
              <span className="flex items-center justify-center">
                <svg className="animate-spin h-5 w-5 mr-3" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                </svg>
                Processing...
              </span>
            ) : (
              'Analyze Report'
            )}
          </button>

          {/* Error Message */}
          {error && (
            <div className="mt-4 p-4 bg-red-100 border border-red-400 text-red-700 rounded-lg">
              <p className="font-semibold">Error:</p>
              <p>{error}</p>
            </div>
          )}
        </div>

        {/* Results */}
        {result && (
          <div className="bg-white rounded-lg shadow-lg p-8">
            {/* Risk Level */}
            <div className="mb-6">
              <h3 className="text-xl font-semibold mb-3">Risk Assessment</h3>
              <div className={`inline-block px-6 py-3 rounded-full font-bold text-lg ${getRiskColor(result.risk_level)}`}>
                {result.risk_level} RISK
              </div>
            </div>

            {/* Simplified Explanation */}
            <div className="mb-6">
              <h3 className="text-xl font-semibold mb-3">Your Report Explained</h3>
              <div className="prose max-w-none bg-blue-50 p-4 rounded-lg">
                <pre className="whitespace-pre-wrap font-sans text-gray-800">
                  {result.simplified_explanation}
                </pre>
              </div>
            </div>

            {/* Abnormal Values */}
            {result.abnormal_values && result.abnormal_values.length > 0 && (
              <div className="mb-6">
                <h3 className="text-xl font-semibold mb-3">⚠️ Values Outside Normal Range</h3>
                <div className="space-y-3">
                  {result.abnormal_values.map((item, index) => (
                    <div key={index} className="bg-yellow-50 border-l-4 border-yellow-400 p-4 rounded">
                      <p className="font-semibold text-gray-800">{item.test}</p>
                      <p className="text-gray-700">
                        Your value: <span className="font-bold">{item.value} {item.unit}</span>
                      </p>
                      <p className="text-sm text-gray-600">
                        Severity: {item.severity}
                      </p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Recommendations */}
            {result.recommendations && result.recommendations.length > 0 && (
              <div className="mb-6">
                <h3 className="text-xl font-semibold mb-3">💡 Recommendations</h3>
                <ul className="space-y-2">
                  {result.recommendations.map((rec, index) => (
                    <li key={index} className="flex items-start">
                      <span className="text-green-500 mr-2">✓</span>
                      <span className="text-gray-700">{rec}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}

            {/* Questions to Ask Doctor */}
            {result.questions_to_ask_doctor && result.questions_to_ask_doctor.length > 0 && (
              <div className="mb-6">
                <h3 className="text-xl font-semibold mb-3">❓ Questions to Ask Your Doctor</h3>
                <ul className="space-y-2">
                  {result.questions_to_ask_doctor.map((question, index) => (
                    <li key={index} className="flex items-start">
                      <span className="text-indigo-500 mr-2">{index + 1}.</span>
                      <span className="text-gray-700">{question}</span>
                    </li>
                  ))}
                </ul>
              </div>
            )}

            {/* Disclaimer */}
            <div className="mt-6 p-4 bg-gray-100 rounded-lg">
              <p className="text-sm text-gray-600">
                <strong>Disclaimer:</strong> This is an AI-generated explanation for educational purposes only. 
                Always consult with a qualified healthcare professional for medical advice and treatment.
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default ReportUpload;


import React, { useState, useEffect } from 'react';
import { Droplets, Thermometer, Wind, Sun, Cloud, Activity, Gauge, AlertCircle, TrendingUp, Database, Cpu, BarChart3 } from 'lucide-react';

const SmartAgricultureSystem = () => {
  const [activeTab, setActiveTab] = useState('sensors');
  const [sensorData, setSensorData] = useState({
    soilMoisture: 65,
    temperature: 24,
    humidity: 70,
    soilPH: 6.5,
    nitrogen: 45,
    phosphorus: 38,
    potassium: 42,
    lightIntensity: 75,
    rainfall: 12
  });
  
  const [predictions, setPredictions] = useState({
    yieldEstimate: 0,
    confidence: 0,
    recommendations: []
  });

  const [isSimulating, setIsSimulating] = useState(false);

  // Simulate real-time sensor updates
  useEffect(() => {
    if (isSimulating) {
      const interval = setInterval(() => {
        setSensorData(prev => ({
          soilMoisture: Math.max(20, Math.min(100, prev.soilMoisture + (Math.random() - 0.5) * 5)),
          temperature: Math.max(15, Math.min(40, prev.temperature + (Math.random() - 0.5) * 2)),
          humidity: Math.max(30, Math.min(100, prev.humidity + (Math.random() - 0.5) * 3)),
          soilPH: Math.max(5, Math.min(8, prev.soilPH + (Math.random() - 0.5) * 0.2)),
          nitrogen: Math.max(20, Math.min(80, prev.nitrogen + (Math.random() - 0.5) * 3)),
          phosphorus: Math.max(20, Math.min(80, prev.phosphorus + (Math.random() - 0.5) * 3)),
          potassium: Math.max(20, Math.min(80, prev.potassium + (Math.random() - 0.5) * 3)),
          lightIntensity: Math.max(40, Math.min(100, prev.lightIntensity + (Math.random() - 0.5) * 5)),
          rainfall: Math.max(0, Math.min(50, prev.rainfall + (Math.random() - 0.5) * 2))
        }));
      }, 2000);
      return () => clearInterval(interval);
    }
  }, [isSimulating]);

  // AI Model Prediction (Simplified Random Forest-like algorithm)
  useEffect(() => {
    const calculateYield = () => {
      // Weighted factors for crop yield prediction
      const moistureScore = (sensorData.soilMoisture / 100) * 0.20;
      const tempScore = (1 - Math.abs(25 - sensorData.temperature) / 25) * 0.15;
      const phScore = (1 - Math.abs(6.5 - sensorData.soilPH) / 2) * 0.10;
      const nScore = (sensorData.nitrogen / 100) * 0.20;
      const pScore = (sensorData.phosphorus / 100) * 0.15;
      const kScore = (sensorData.potassium / 100) * 0.10;
      const lightScore = (sensorData.lightIntensity / 100) * 0.10;
      
      const totalScore = moistureScore + tempScore + phScore + nScore + pScore + kScore + lightScore;
      const yieldEstimate = (totalScore * 8.5).toFixed(2); // tons per hectare
      const confidence = (totalScore * 100).toFixed(1);
      
      // Generate recommendations
      const recs = [];
      if (sensorData.soilMoisture < 50) recs.push('Increase irrigation');
      if (sensorData.nitrogen < 40) recs.push('Apply nitrogen fertilizer');
      if (sensorData.soilPH < 6.0) recs.push('Add lime to increase pH');
      if (sensorData.soilPH > 7.5) recs.push('Add sulfur to decrease pH');
      if (sensorData.temperature > 32) recs.push('Consider shade netting');
      if (recs.length === 0) recs.push('Conditions optimal');
      
      setPredictions({ yieldEstimate, confidence, recommendations: recs });
    };
    
    calculateYield();
  }, [sensorData]);

  const sensors = [
    { name: 'Soil Moisture Sensor', icon: Droplets, value: sensorData.soilMoisture, unit: '%', color: 'text-blue-500', desc: 'Measures volumetric water content in soil' },
    { name: 'Temperature Sensor', icon: Thermometer, value: sensorData.temperature, unit: '°C', color: 'text-red-500', desc: 'DHT22 for ambient temperature monitoring' },
    { name: 'Humidity Sensor', icon: Cloud, value: sensorData.humidity, unit: '%', color: 'text-cyan-500', desc: 'Relative humidity measurement' },
    { name: 'Soil pH Sensor', icon: Activity, value: sensorData.soilPH, unit: 'pH', color: 'text-green-500', desc: 'Measures soil acidity/alkalinity' },
    { name: 'NPK Sensor', icon: Gauge, value: `N:${sensorData.nitrogen.toFixed(0)} P:${sensorData.phosphorus.toFixed(0)} K:${sensorData.potassium.toFixed(0)}`, unit: 'ppm', color: 'text-yellow-600', desc: 'Nitrogen, Phosphorus, Potassium levels' },
    { name: 'Light Intensity', icon: Sun, value: sensorData.lightIntensity, unit: '%', color: 'text-orange-500', desc: 'PAR sensor for photosynthesis measurement' },
    { name: 'Rain Gauge', icon: Wind, value: sensorData.rainfall, unit: 'mm', color: 'text-indigo-500', desc: 'Precipitation measurement' }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50 p-6">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="bg-white rounded-2xl shadow-lg p-6 mb-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-800 flex items-center gap-3">
                <Activity className="text-green-600" size={36} />
                Smart Agriculture IoT System
              </h1>
              <p className="text-gray-600 mt-2">AI-Powered Crop Yield Prediction & Monitoring</p>
            </div>
            <button
              onClick={() => setIsSimulating(!isSimulating)}
              className={`px-6 py-3 rounded-lg font-semibold transition-all ${
                isSimulating 
                  ? 'bg-red-500 hover:bg-red-600 text-white' 
                  : 'bg-green-500 hover:bg-green-600 text-white'
              }`}
            >
              {isSimulating ? 'Stop Simulation' : 'Start Simulation'}
            </button>
          </div>
        </div>

        {/* Navigation Tabs */}
        <div className="bg-white rounded-2xl shadow-lg mb-6">
          <div className="flex border-b">
            {[
              { id: 'sensors', label: 'IoT Sensors', icon: Gauge },
              { id: 'ai', label: 'AI Prediction Model', icon: Cpu },
              { id: 'dataflow', label: 'Data Flow Diagram', icon: Database }
            ].map(tab => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex-1 flex items-center justify-center gap-2 py-4 font-semibold transition-all ${
                  activeTab === tab.id
                    ? 'text-green-600 border-b-2 border-green-600 bg-green-50'
                    : 'text-gray-600 hover:bg-gray-50'
                }`}
              >
                <tab.icon size={20} />
                {tab.label}
              </button>
            ))}
          </div>
        </div>

        {/* Content */}
        {activeTab === 'sensors' && (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {sensors.map((sensor, idx) => (
                <div key={idx} className="bg-white rounded-xl shadow-md p-6 hover:shadow-xl transition-shadow">
                  <div className="flex items-start justify-between mb-4">
                    <sensor.icon className={sensor.color} size={32} />
                    <span className={`text-2xl font-bold ${sensor.color}`}>
                      {sensor.value}{sensor.unit}
                    </span>
                  </div>
                  <h3 className="font-semibold text-gray-800 mb-2">{sensor.name}</h3>
                  <p className="text-sm text-gray-600">{sensor.desc}</p>
                  <div className="mt-3 h-2 bg-gray-200 rounded-full overflow-hidden">
                    <div 
                      className={`h-full ${sensor.color.replace('text', 'bg')} transition-all duration-500`}
                      style={{ width: `${typeof sensor.value === 'number' ? (sensor.value / (sensor.unit === 'pH' ? 14 : 100)) * 100 : 50}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {activeTab === 'ai' && (
          <div className="space-y-6">
            <div className="bg-white rounded-xl shadow-lg p-6">
              <h2 className="text-2xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                <Cpu className="text-purple-600" />
                AI Prediction Model: Random Forest Regressor
              </h2>
              <div className="grid md:grid-cols-2 gap-6">
                <div>
                  <h3 className="font-semibold text-lg mb-3 text-gray-700">Model Architecture</h3>
                  <div className="space-y-3 text-sm">
                    <div className="bg-purple-50 p-4 rounded-lg">
                      <strong className="text-purple-700">Algorithm:</strong> Random Forest Ensemble
                      <p className="text-gray-600 mt-1">100 decision trees with bagging</p>
                    </div>
                    <div className="bg-blue-50 p-4 rounded-lg">
                      <strong className="text-blue-700">Input Features (9):</strong>
                      <ul className="list-disc list-inside text-gray-600 mt-1">
                        <li>Soil moisture, Temperature, Humidity</li>
                        <li>Soil pH, NPK levels</li>
                        <li>Light intensity, Rainfall</li>
                      </ul>
                    </div>
                    <div className="bg-green-50 p-4 rounded-lg">
                      <strong className="text-green-700">Output:</strong> Crop yield (tons/hectare)
                      <p className="text-gray-600 mt-1">Continuous regression value</p>
                    </div>
                    <div className="bg-orange-50 p-4 rounded-lg">
                      <strong className="text-orange-700">Training:</strong> Historical farm data
                      <p className="text-gray-600 mt-1">3 years of sensor + yield data</p>
                    </div>
                  </div>
                </div>
                
                <div>
                  <h3 className="font-semibold text-lg mb-3 text-gray-700">Current Prediction</h3>
                  <div className="bg-gradient-to-br from-green-100 to-blue-100 rounded-xl p-6 mb-4">
                    <div className="text-center">
                      <TrendingUp className="mx-auto text-green-600 mb-2" size={48} />
                      <div className="text-4xl font-bold text-gray-800">{predictions.yieldEstimate}</div>
                      <div className="text-gray-600">tons per hectare</div>
                      <div className="mt-3 text-sm">
                        <span className="bg-white px-3 py-1 rounded-full font-semibold">
                          Confidence: {predictions.confidence}%
                        </span>
                      </div>
                    </div>
                  </div>
                  
                  <h3 className="font-semibold text-lg mb-3 text-gray-700">Recommendations</h3>
                  <div className="space-y-2">
                    {predictions.recommendations.map((rec, idx) => (
                      <div key={idx} className="flex items-start gap-2 bg-yellow-50 p-3 rounded-lg">
                        <AlertCircle className="text-yellow-600 flex-shrink-0 mt-0.5" size={18} />
                        <span className="text-sm text-gray-700">{rec}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'dataflow' && (
          <div className="bg-white rounded-xl shadow-lg p-6">
            <h2 className="text-2xl font-bold text-gray-800 mb-6 flex items-center gap-2">
              <Database className="text-blue-600" />
              System Data Flow Diagram
            </h2>
            <div className="space-y-6">
              {/* Data Flow Visualization */}
              <div className="relative">
                {/* Layer 1: IoT Sensors */}
                <div className="bg-gradient-to-r from-blue-100 to-cyan-100 rounded-lg p-4 mb-4">
                  <h3 className="font-bold text-lg mb-3 text-gray-800">Layer 1: IoT Sensor Network</h3>
                  <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
                    {['Soil Sensors', 'Weather Station', 'NPK Sensors', 'Light Sensors'].map((s, i) => (
                      <div key={i} className="bg-white p-3 rounded-lg text-center shadow-sm">
                        <Gauge className="mx-auto mb-1 text-blue-600" size={24} />
                        <div className="text-xs font-semibold">{s}</div>
                      </div>
                    ))}
                  </div>
                </div>
                
                <div className="flex justify-center my-2">
                  <div className="text-center">
                    <div className="text-2xl text-gray-400">↓</div>
                    <div className="text-xs text-gray-600">Real-time data stream</div>
                  </div>
                </div>

                {/* Layer 2: Edge Computing */}
                <div className="bg-gradient-to-r from-purple-100 to-pink-100 rounded-lg p-4 mb-4">
                  <h3 className="font-bold text-lg mb-3 text-gray-800">Layer 2: Edge Gateway</h3>
                  <div className="grid md:grid-cols-3 gap-3">
                    <div className="bg-white p-3 rounded-lg shadow-sm">
                      <Database className="mx-auto mb-2 text-purple-600" size={28} />
                      <div className="text-sm font-semibold text-center">Data Aggregation</div>
                      <div className="text-xs text-gray-600 text-center mt-1">MQTT Protocol</div>
                    </div>
                    <div className="bg-white p-3 rounded-lg shadow-sm">
                      <Activity className="mx-auto mb-2 text-purple-600" size={28} />
                      <div className="text-sm font-semibold text-center">Preprocessing</div>
                      <div className="text-xs text-gray-600 text-center mt-1">Filtering & Validation</div>
                    </div>
                    <div className="bg-white p-3 rounded-lg shadow-sm">
                      <AlertCircle className="mx-auto mb-2 text-purple-600" size={28} />
                      <div className="text-sm font-semibold text-center">Local Alerts</div>
                      <div className="text-xs text-gray-600 text-center mt-1">Threshold Monitoring</div>
                    </div>
                  </div>
                </div>

                <div className="flex justify-center my-2">
                  <div className="text-center">
                    <div className="text-2xl text-gray-400">↓</div>
                    <div className="text-xs text-gray-600">Cloud transmission</div>
                  </div>
                </div>

                {/* Layer 3: Cloud AI Processing */}
                <div className="bg-gradient-to-r from-green-100 to-emerald-100 rounded-lg p-4 mb-4">
                  <h3 className="font-bold text-lg mb-3 text-gray-800">Layer 3: Cloud AI Engine</h3>
                  <div className="grid md:grid-cols-2 gap-3">
                    <div className="bg-white p-4 rounded-lg shadow-sm">
                      <Cpu className="mx-auto mb-2 text-green-600" size={32} />
                      <div className="text-sm font-semibold text-center">ML Model Training</div>
                      <div className="text-xs text-gray-600 mt-2">
                        • Feature engineering<br/>
                        • Random Forest training<br/>
                        • Model optimization
                      </div>
                    </div>
                    <div className="bg-white p-4 rounded-lg shadow-sm">
                      <BarChart3 className="mx-auto mb-2 text-green-600" size={32} />
                      <div className="text-sm font-semibold text-center">Prediction Engine</div>
                      <div className="text-xs text-gray-600 mt-2">
                        • Real-time inference<br/>
                        • Yield forecasting<br/>
                        • Recommendation system
                      </div>
                    </div>
                  </div>
                </div>

                <div className="flex justify-center my-2">
                  <div className="text-center">
                    <div className="text-2xl text-gray-400">↓</div>
                    <div className="text-xs text-gray-600">Results & Actions</div>
                  </div>
                </div>

                {/* Layer 4: User Interface */}
                <div className="bg-gradient-to-r from-orange-100 to-yellow-100 rounded-lg p-4">
                  <h3 className="font-bold text-lg mb-3 text-gray-800">Layer 4: User Interface & Actions</h3>
                  <div className="grid md:grid-cols-3 gap-3">
                    <div className="bg-white p-3 rounded-lg shadow-sm text-center">
                      <div className="text-sm font-semibold">Dashboard</div>
                      <div className="text-xs text-gray-600 mt-1">Real-time monitoring</div>
                    </div>
                    <div className="bg-white p-3 rounded-lg shadow-sm text-center">
                      <div className="text-sm font-semibold">Alerts</div>
                      <div className="text-xs text-gray-600 mt-1">SMS/Email notifications</div>
                    </div>
                    <div className="bg-white p-3 rounded-lg shadow-sm text-center">
                      <div className="text-sm font-semibold">Automation</div>
                      <div className="text-xs text-gray-600 mt-1">Irrigation control</div>
                    </div>
                  </div>
                </div>
              </div>

              {/* Technical Stack */}
              <div className="bg-gray-50 rounded-lg p-4 mt-6">
                <h3 className="font-bold text-lg mb-3 text-gray-800">Technology Stack</h3>
                <div className="grid md:grid-cols-4 gap-4 text-sm">
                  <div>
                    <div className="font-semibold text-blue-700">Hardware</div>
                    <div className="text-gray-600">Arduino, ESP32, Raspberry Pi</div>
                  </div>
                  <div>
                    <div className="font-semibold text-purple-700">Protocol</div>
                    <div className="text-gray-600">MQTT, HTTP, LoRaWAN</div>
                  </div>
                  <div>
                    <div className="font-semibold text-green-700">AI/ML</div>
                    <div className="text-gray-600">Python, TensorFlow, Scikit-learn</div>
                  </div>
                  <div>
                    <div className="font-semibold text-orange-700">Cloud</div>
                    <div className="text-gray-600">AWS IoT, Azure ML</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default SmartAgricultureSystem;
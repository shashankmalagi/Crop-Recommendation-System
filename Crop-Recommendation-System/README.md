# 🌾 Crop Recommendation System

An offline Machine Learning project that predicts the most suitable crop to grow based on soil nutrients (N, P, K), temperature, humidity, pH, and rainfall.

## 🧠 Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- RandomForestClassifier

## ⚙️ Features
- Works completely offline
- Takes custom input values
- Shows recommended crop
- Easy to train and modify dataset

## 📁 Dataset Example
| N | P | K | temperature | humidity | ph | rainfall | label |
|---|---|---|--------------|-----------|----|-----------|--------|
| 90 | 42 | 43 | 20.8 | 82.0 | 6.5 | 202 | rice |

## 🚀 How to Run
1. Clone or download the repository  
2. Install dependencies:  
   ```bash
   pip install -r requirements.txt
   ```
3. Run the project:  
   ```bash
   python src/crop_predictor.py
   ```

## 📸 Output Example
```
Enter soil and climate data:
Nitrogen: 85
Phosphorus: 58
Potassium: 41
Temperature (°C): 21.3
Humidity (%): 80
pH value: 6.7
Rainfall: 190
✅ Recommended Crop: maize
```

## 📜 License
Open-source under the MIT License.

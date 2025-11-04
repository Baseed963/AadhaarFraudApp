# AadhaarFraudApp

An AI-powered Flask web application that detects potential Aadhaar card fraud by extracting data from uploaded ID images using OCR, applying heuristic rules, and running a machine learning classifier to estimate fraud likelihood.

---

## 🚀 Overview

This project integrates Optical Character Recognition (OCR) and rule-based + machine learning–based verification logic to analyze Aadhaar card images and detect potential fraud patterns.  
It’s meant as a **proof of concept** for document authenticity checking — **not** as a production or legal verification system.

---

## 🧩 Key Features
- 📷 **Image Upload** — Upload an Aadhaar card image (JPG, PNG, etc.)
- 🧠 **OCR Extraction** — Extracts name, DOB, Aadhaar number, and other key fields
- ⚙️ **Matching Logic** — Checks data patterns and field validity (e.g., digit count, format)
- 🧮 **Machine Learning Classifier** — Predicts whether the document may be fake or tampered
- 📊 **Scoring System** — Combines heuristics and model outputs into a fraud risk score
- 💻 **Web Interface** — Simple Flask-based frontend for quick testing

---

## 🏗️ Project Structure

```
AadhaarFraudApp/
│
├── app.py                # Flask web app entry point
├── ocr.py                # OCR extraction logic
├── matching_logic.py     # Rule-based checks and field validation
├── classification.py     # ML model prediction logic
├── score_logic.py        # Risk scoring logic
│
├── templates/            # HTML templates for Flask
├── static/               # CSS/JS/static files
├── uploads/              # Temporary uploaded images (ignored in .gitignore)
│
├── requirements.txt      # Dependencies
└── README.md             # Project documentation
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/Baseed963/AadhaarFraudApp.git
cd AadhaarFraudApp
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate      # On Windows
# source venv/bin/activate  # On macOS/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
python app.py
```
Then open your browser at **http://127.0.0.1:5000/**.

---

## 🧠 How It Works

1. **Upload Aadhaar Image:** The user uploads an image via the web interface.  
2. **OCR Processing:** `ocr.py` uses a text recognition engine (like Tesseract) to extract data.  
3. **Logic & Validation:** `matching_logic.py` checks for common fake patterns or inconsistencies.  
4. **ML Prediction:** `classification.py` runs a trained ML model to predict fraud likelihood.  
5. **Risk Scoring:** `score_logic.py` merges both rule-based and ML predictions into a fraud probability.  
6. **Result Displayed:** The app returns the extracted data and a fraud risk score.

---

## 🧰 Technologies Used
- **Python 3.8+**
- **Flask** — web framework  
- **OpenCV / Pillow** — image processing  
- **Pytesseract** — OCR extraction  
- **Scikit-learn / XGBoost** — machine learning model  
- **HTML / CSS / JS** — front-end

---

## ⚠️ Security & Privacy Disclaimer

⚠️ **Do NOT upload real Aadhaar cards.**  
This app is for research and demonstration **only**.  
Aadhaar numbers and personal data are protected by law in India.  
Use synthetic or blurred sample data to avoid privacy violations.

If you plan to deploy this, you **must**:
- Encrypt all uploads and connections (use HTTPS)
- Auto-delete uploaded files immediately after processing
- Disable logs that store personal data
- Obtain legal consent before handling real Aadhaar data

---

## 🧪 Example Usage

1. Start the app  
2. Go to `http://127.0.0.1:5000/`  
3. Upload an image (e.g., a test Aadhaar-like sample)
4. View extracted text and fraud score on the results page

---

## 🧩 Future Enhancements
- Integrate **deep learning OCR** for higher accuracy  
- Add **image forgery detection** (blur, tamper, texture analysis)  
- Deploy via **Docker + Gunicorn** for production testing  
- Add a **REST API** for automated document checks  
- Secure database integration for storing test results  

---

## 🪪 License
This project currently has no explicit license — default GitHub copyright applies.  
If you plan to make it open-source, add an **MIT** or **Apache-2.0** license file.

---

## 👨‍💻 Author
**Abdul Baseed**  
Project Repository: [AadhaarFraudApp](https://github.com/Baseed963/AadhaarFraudApp)

---

## 💬 Notes
This repository represents an **early-stage prototype** of an intelligent document validation system.  
Accuracy depends on the OCR quality and the ML model training data.  
Treat this as a **research/learning project**, not a certified fraud detection system.

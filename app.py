from flask import Flask, render_template, request, redirect, url_for
import os
from ocr import extract_text_from_image
from classification import predict_fraud

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

@app.route('/')
def home():
    return render_template('index.html')

# 🔽 This is the new upload route
@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return redirect(url_for('home'))
    
    file = request.files['file']
    if file.filename == '':
        return redirect(url_for('home'))
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    extracted_text = extract_text_from_image(filepath)
    fraud_score, result = predict_fraud(extracted_text)

    return render_template('index.html', text=extracted_text, score=fraud_score, result=result)

if __name__ == '__main__':
    app.run(debug=True)

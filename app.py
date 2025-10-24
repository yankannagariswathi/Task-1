from flask import Flask, render_template, request, jsonify
from resume_processor import extract_text_from_pdf, extract_text_from_docx, calculate_resume_score

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_resume():
    file = request.files['resume']

    if file.filename.endswith('.pdf'):
        text = extract_text_from_pdf(file)
    elif file.filename.endswith('.docx'):
        text = extract_text_from_docx(file)
    else:
        return jsonify({'error': 'Unsupported file type. Please upload PDF or DOCX.'}), 400

    result = calculate_resume_score(text)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)

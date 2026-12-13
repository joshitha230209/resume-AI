from flask import Flask, render_template, request, jsonify
from analyzer import ResumeAnalyzer

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024  # 2 MB upload limit
analyzer = ResumeAnalyzer()

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/analyze")
def analyze():
    resume_text = request.form.get("resume_text", "").strip()
    job_description = request.form.get("job_description", "").strip()
    uploaded_file = request.files.get("resume_file")

    if uploaded_file and uploaded_file.filename:
        if not uploaded_file.filename.lower().endswith(".txt"):
            return jsonify({"error": "Please upload a .txt file. You can also paste your resume text."}), 400
        try:
            resume_text = uploaded_file.read().decode("utf-8-sig").strip()
        except UnicodeDecodeError:
            return jsonify({"error": "The text file must use UTF-8 encoding."}), 400

    if not resume_text:
        return jsonify({"error": "Please upload a TXT resume or paste your resume text."}), 400
    if not job_description:
        return jsonify({"error": "Please enter the job description."}), 400

    result = analyzer.analyze(resume_text, job_description)
    return jsonify(result)

@app.errorhandler(413)
def too_large(_error):
    return jsonify({"error": "File is too large. Please use a TXT file under 2 MB."}), 413

if __name__ == "__main__":
    app.run(debug=True)

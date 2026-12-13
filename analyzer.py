import re

class ResumeAnalyzer:
    """A lightweight, explainable resume-to-job skill matcher."""

    SKILLS = {
        "Python": ["python"],
        "Java": ["java"],
        "C++": ["c++", "cpp"],
        "JavaScript": ["javascript", "js"],
        "HTML": ["html"],
        "CSS": ["css"],
        "React": ["react", "react.js"],
        "Flask": ["flask"],
        "Django": ["django"],
        "SQL": ["sql", "mysql", "postgresql", "sqlite"],
        "MongoDB": ["mongodb"],
        "Data Analysis": ["data analysis", "data analytics"],
        "Machine Learning": ["machine learning", "ml"],
        "Deep Learning": ["deep learning"],
        "Natural Language Processing": ["natural language processing", "nlp"],
        "Pandas": ["pandas"],
        "NumPy": ["numpy"],
        "Matplotlib": ["matplotlib"],
        "Git": ["git", "github"],
        "Docker": ["docker"],
        "AWS": ["aws", "amazon web services"],
        "Communication": ["communication", "presentation skills"],
        "Problem Solving": ["problem solving", "problem-solving"],
        "Teamwork": ["teamwork", "team work", "collaboration"],
        "Leadership": ["leadership"],
        "Excel": ["excel", "spreadsheets"],
        "REST API": ["rest api", "restful api"],
        "OOP": ["object oriented programming", "oop"],
        "Data Structures": ["data structures", "dsa"],
        "Algorithms": ["algorithms"],
    }

    def _contains_term(self, text, term):
        # Word boundaries avoid matching short skills inside unrelated words.
        pattern = r"(?<![a-z0-9+#])" + re.escape(term.lower()) + r"(?![a-z0-9+#])"
        return re.search(pattern, text.lower()) is not None

    def extract_skills(self, text):
        found = []
        for skill, aliases in self.SKILLS.items():
            if any(self._contains_term(text, alias) for alias in aliases):
                found.append(skill)
        return found

    def analyze(self, resume_text, job_description):
        resume_skills = self.extract_skills(resume_text)
        job_skills = self.extract_skills(job_description)

        matched = [skill for skill in job_skills if skill in resume_skills]
        missing = [skill for skill in job_skills if skill not in resume_skills]
        score = round((len(matched) / len(job_skills)) * 100) if job_skills else 0

        suggestions = [
            "Use clear headings such as Education, Skills, Projects, and Experience.",
            "Describe projects with action verbs and measurable results where possible.",
            "Include relevant skills only when you genuinely have them.",
        ]
        if missing:
            suggestions.insert(0, "Review the missing job-related skills below. Add them only if you have actually used them.")
        if not job_skills:
            suggestions.insert(0, "The job description did not contain skills from the built-in list. Add specific technical and soft skills to improve matching.")

        return {
            "score": score,
            "matched_skills": matched,
            "missing_skills": missing,
            "resume_skills": resume_skills,
            "job_skills": job_skills,
            "suggestions": suggestions,
            "note": "This is a rule-based skill match, not an automated hiring decision or a full AI assessment."
        }

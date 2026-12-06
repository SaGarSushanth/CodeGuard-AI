from fastapi import FastAPI
from backend.analyzer import analyze_code
from backend.bug_detector import detect_bugs
from backend.security_checker import check_security
from pylint_checker import check_code_quality
from ml.ai_reviewer import review_code

app = FastAPI(title="CodeGuard AI")

@app.get("/")
def home():
    return {"message": "CodeGuard AI is running"}

@app.post("/analyze")
def analyze(data: dict):

    code = data.get("code", "")

    return {
        "analysis": analyze_code(code),
        "bugs": detect_bugs(code),
        "security": check_security(code),
        "code_quality": check_code_quality(code)
    }

@app.post("/ai-review")
def ai_review(data: dict):
    code = data.get("code", "")

    if not code.strip():
        return {
            "status": "error",
            "message": "Code cannot be empty"
        }

    return review_code(code)
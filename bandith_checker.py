import json 
import subprocess
import sys 
import tempfile
import os

def check_security(code):
    """Check Python code for potential security issues."""

    temp_file = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            delete=False,
            encoding="utf-8",
            dir=os.getcwd()
        ) as file:
            file.write(code)
            temp_file = os.path.abspath(file.name)

        process = subprocess.run(
            [
                sys.executable,
                "-m",
                "bandit",
                "-f",
                "json",
                temp_file
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        if not process.stdout:
            raise RuntimeError(
                process.stderr.strip() or "Bandit did not return a report."
            )

        report = json.loads(process.stdout)
        issues = []

        for item in report.get("results",[]):
            issues.append({
                "severity":
                item.get("issue_severity"),
                "confidence":
                item.get("issue_confidence"),
                "message":
                item.get("issue_text"),
                "line":
                item.get("line_number"),
                "test_id":
                item.get("test_id")
            })

        return {
            "status": "success",
            "total_issues": len(issues),
            "issues": issues
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }

    finally:
        if temp_file and os.path.exists(temp_file):
            os.remove(temp_file)
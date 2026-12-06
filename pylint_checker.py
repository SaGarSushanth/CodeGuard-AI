import json
import subprocess
import sys


def check_code_quality(code):
    """Check Python code quality using Pylint."""

    try:
        process = subprocess.run(
            [
                sys.executable,
                "-m",
                "pylint",
                "--output-format=json",
                "--from-stdin",
                "submitted_code.py"
            ],
            input=code,
            capture_output=True,
            text=True,
            timeout=30
        )

        messages = json.loads(process.stdout or "[]")

        results = []

        for message in messages:
            results.append({
                "type": message.get("type"),
                "message": message.get("message"),
                "line": message.get("line"),
                "symbol": message.get("symbol")
            })

        return {
            "status": "success",
            "total_issues": len(results),
            "issues": results
        }

    except subprocess.TimeoutExpired:
        return {
            "status": "error",
            "message": "Pylint analysis timed out."
        }

    except json.JSONDecodeError:
        return {
            "status": "error",
            "message": "Unable to read Pylint results."
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
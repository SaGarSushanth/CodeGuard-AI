import ast 
import subprocess 
import sys
import tempfile
import os 
import json

def check_security(code: str):
    issues = []

    # 1. Python AST security checks
    try:
        tree = ast.parse(code)

        for node in ast.walk(tree):

            # Detect dangerous eval()
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    if node.func.id in ["eval", "exec"]:
                        issues.append({
                            "type": "Security Risk",
                            "message": f"Dangerous function {node.func.id}() detected",
                            "line": node.lineno
                        })

            # Detect hardcoded passwords
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        if any(word in target.id.lower()
                               for word in ["password", "secret", "api_key"]):
                            issues.append({
                                "type": "Security Risk",
                                "message": "Possible hardcoded secret detected",
                                "line": node.lineno
                            })

    except SyntaxError as error:
        issues.append({
            "type": "Syntax Error",
            "message": str(error),
            "line": error.lineno
        })

    # 2. Bandit security scanner
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            delete=False,
            encoding="utf-8"
        ) as file:
            file.write(code)
            file_path = file.name

        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "bandit",
                "-f",
                "json",
                file_path
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        if not result.stdout:
            raise RuntimeError(
                result.stderr.strip() or "Bandit did not return a report."
            )

        data = json.loads(result.stdout)

        for issue in data.get("results", []):
            issues.append({
                "type": "Bandit Security Issue",
                "message": issue.get("issue_text"),
                "line": issue.get("line_number"),
                "severity": issue.get("issue_severity")
            })

    except Exception as error:
        issues.append({
            "type": "Scanner Error",
            "message": str(error)
        })

    finally:
        if "file_path" in locals() and os.path.exists(file_path):
            os.remove(file_path)

    return {
        "security_status": "Issues Found" if issues else "Secure",
        "total_issues": len(issues),
        "issues": issues
    }
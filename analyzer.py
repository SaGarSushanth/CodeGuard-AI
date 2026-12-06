import ast


def analyze_code(code):
    """Analyze Python code using the AST module."""

    result = {
        "status": "success",
        "functions": [],
        "classes": [],
        "variables": [],
        "imports": [],
        "bugs": [],
        "syntax_errors": []
    }

    # Step 1: Parse Python code
    try:
        tree = ast.parse(code)
    except SyntaxError as error:
        result["status"] = "error"
        result["syntax_errors"].append(
            f"{error.msg} at line {error.lineno}"
        )
        return result

    # Step 2: Analyze code structure
    for node in ast.walk(tree):

        # Detect functions
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            result["functions"].append(node.name)

        # Detect classes
        elif isinstance(node, ast.ClassDef):
            result["classes"].append(node.name)

        # Detect variables
        elif isinstance(node, ast.Name):
            if isinstance(node.ctx, ast.Store):
                result["variables"].append(node.id)

        # Detect imports
        elif isinstance(node, ast.Import):
            for alias in node.names:
                result["imports"].append(alias.name)

        elif isinstance(node, ast.ImportFrom):
            result["imports"].append(node.module or "")

        # Detect dangerous function calls
        elif isinstance(node, ast.Call):

            # Detect eval() and exec()
            if isinstance(node.func, ast.Name):
                if node.func.id in ["eval", "exec"]:
                    result["bugs"].append(
                        f"Potentially dangerous {node.func.id}() "
                        f"at line {node.lineno}"
                    )

            # Detect subprocess with shell=True
            if isinstance(node.func, ast.Attribute):
                if node.func.attr in ["call", "run", "Popen"]:
                    for keyword in node.keywords:
                        if (
                            keyword.arg == "shell"
                            and isinstance(keyword.value, ast.Constant)
                            and keyword.value.value is True
                        ):
                            result["bugs"].append(
                                f"Potential shell injection risk "
                                f"at line {node.lineno}"
                            )

    # Remove duplicate variables
    result["variables"] = sorted(set(result["variables"]))

    return result
import json
import urllib.request
import urllib.error

def review_code(code):
    """Review python code using a local ollama."""

    prompt = f"""
You are CodeGuard AI, an expert python code reviewer.

Analyze the following python code.
1.Identify possible bugs.
2.Identify security risks.
3.Explain code quality problems.
4.Suggest improvements.
5.Provide corrected code where necessary.

python code:
{code}

Give your responce in simple, clear sections.
"""

    data = {
        "model":"qwen2.5-coder:3b",
        "prompt": prompt,
        "stream": False
    }

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(data).encode("utf-8"),
        headers={"content-Type":"application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))
        return {
            "status": "success",
            "review": result.get("response", "")
        }
    except urllib.error.URLError as error:
        return {
            "status": "error",
            "message": f"Could not connect to ollama: {error}"
        }
    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
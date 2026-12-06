from backend.bug_detector import detect_bugs


code = """
result = 10 / 0
"""

print(detect_bugs(code))

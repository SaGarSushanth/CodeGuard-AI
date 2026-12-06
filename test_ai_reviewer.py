from ml.ai_reviewer import review_code

sample_code = """
def divide(a, b):
    return a / b
    
print(divide(10, 0))"""

result = review_code(sample_code)

print("\nCODEGUARD AI - AR REVIEW")
print("--------------------------")

if result["status"] == "success":
    print(result["review"])

else:
    print(result["message"])
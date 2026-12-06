from bandith_checker import check_security

sample_code = """
import subprocess
subprocess.call("ls",shell = True)
"""

result = check_security(sample_code)

print("\nCODEGUARD AI - SECURITY REPORT")
print("--------------------------------")
print("status:", result["status"])

if result["status"] == "success":
    print("Total issues:", result["total_issues"])

    for issue in result["issues"]:
        print("\nseverity:", issue["severity"])
        print("message:", issue["message"])
        print("Line:", issue["line"])

else:
    print(result["message"])
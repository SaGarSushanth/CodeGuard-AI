import streamlit as st
import requests
import json
from pdf_report import generate_report

def count_findings(data):
    if isinstance(data, list):
        return len(data)

    if isinstance(data, dict):
        if "total_issues" in data:
            try:
                return int(data["total_issues"])
            except (ValueError, TypeError):
                pass

        for key in ["issues", "bugs", "results"]:
            if isinstance(data.get(key), list):
                return len(data[key])

    return 0


st.set_page_config(
    page_title="CodeGuard AI",
    page_icon="🔥",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.title("🔥 CodeGuard AI")
st.subheader("Intelligent python code reviewer")

st.markdown("Analyze python code, detect bugs, identify security risks"
            "and receive AI-powered suggestions.")

code = st.text_area(
    "paste your python code here",
    height=300,
    placeholder="Enter python code...."
)

col1, col2 = st.columns(2)

with col1:
    analyze = st.button("😊 Analyze code", use_container_width=True)

with col2:
    ai_review = st.button("👓 AI code Review", use_container_width=True)

if analyze:
    if not code.strip():
        st.warning("please enter python code.")
    else:
        try:
            with st.spinner("Analyzing your code..."):
                response = requests.post(
                    f"{API_URL}/analyze",
                    json={"code": code},
                    timeout=60
                )
                response.raise_for_status()
                result = response.json()


                bug_count = count_findings(result.get("bugs",[]))
                security_data = result.get("security", {})

                security_issues = security_data.get("issues", [])

                security_count = sum(
                    1 for issue in security_issues
                    if issue.get("type") != "Scanner Error"
                )

                scanner_errors = sum(
                    1 for issue in security_issues
                    if issue.get("type") == "Scanner Error"
                )

                security_score = max(0, 100 - security_count * 15)
                quality_score = max(0, 100 - (bug_count * 10) - (security_count * 5))

                st.subheader("📊 code health dashboard")

                c1, c2, c3 = st.columns(3)

                c1.metric("security score",
                          f"{security_score}/100")
                c2.metric("code quality score",f"{quality_score}/100")
                c3.metric("Detected Bugs", bug_count)

                st.progress(security_score / 100)

                st.subheader("📋 Overall Code Health")

                overall_score = round(
                (security_score + quality_score) / 2
               )

                st.metric("Overall Code Health", f"{overall_score}/100")

                if overall_score >= 80:
                 st.success("Excellent code health!")
                elif overall_score >= 60:
                 st.warning("Moderate code health. Improvements recommended.")
                else:
                 st.error("Poor code health. Immediate improvements required.")

                if scanner_errors > 0:
                    st.warning(
                        f"Scanner diagnostics:{scanner_errors} scanner error(s). "
                        "some security checks may be incomplete."
                    )

                else:
                    st.success("All security scans completed without scanner errors.")

                st.download_button(
                    label="👉 Download Analysis Report",
                    data=json.dumps(result, indent=4),
                    file_name="CodeGuard_AI_Report.json",
                    mime="application/json"
                )

            st.success("code analysis completed!")
            st.subheader("Analysis Results")
            for section, details in result.items():
                with st.expander(section.replace("_", " ").title(), expanded=True):
                    st.json(details)

            security_data = result.get("security", {})
            security_issues = security_data.get("issues", [])

            st.subheader("🛡️ Vulnerability Severity Report")

            severity_counts = {
                "Critical": 0,
                "High": 0,
                "Medium": 0,
                "Low": 0
            }

            for issue in security_issues:
                if issue.get("type") == "Scanner Error":
                    continue

                message = issue.get("message", "").lower()

                if "eval()" in message or "exec()" in message:
                    severity = "High"
                elif "hardcoded secret" in message:
                    severity = "High"
                elif "syntax" in message:
                    severity = "Medium"
                else:
                    severity = "Low"

                severity_counts[severity] += 1

                st.markdown(
                    f"*{severity} Severity* — {issue.get('message', 'Unknown issue')} "
                    f"(Line: {issue.get('line', 'N/A')})"
                )

            c1, c2, c3, c4 = st.columns(4)

            c1.metric("Critical", severity_counts["Critical"])
            c2.metric("High", severity_counts["High"])
            c3.metric("Medium", severity_counts["Medium"])
            c4.metric("Low", severity_counts["Low"])

            st.subheader("📊 Vulnerability Analytics")

            total_vulnerabilities = sum(severity_counts.values())
            for severity, count in severity_counts.items():
                share = count / total_vulnerabilities if total_vulnerabilities else 0
                st.progress(share, text=f"{severity}: {count}")

            st.caption("Distribution of detected security vulnerabilities.")

            try:
                pdf_path = generate_report(result)

                with open(pdf_path, "rb") as pdf_file:
                    pdf_data = pdf_file.read()

                st.download_button(
                    label="📄 Download PDF Security Report",
                    data=pdf_data,
                    file_name="CodeGuard_AI_Security_Report.pdf",
                    mime="application/pdf"
                )

                st.success("PDF report generated successfully!")

            except OSError as error:
                st.error(f"PDF generation failed: {error}")

        except requests.RequestException as error:
            st.error(f"API connection error: {error}")

if ai_review:
    if not code.strip():
        st.warning("please enter python code.")
    else:
        try:
            with st.spinner("AI is reviewing your code..."):
                response = requests.post(
                    f"{API_URL}/ai-review",
                    json={"code": code},
                    timeout=180
                )
                response.raise_for_status()
                result = response.json()

            st.success("AI review completed!")
            st.subheader("AI review Results")
            st.json(result)
        except requests.RequestException as error:
            st.error(f"AI review error: {error}")

st.divider()
st.caption("CodeGuard AI | python code Analysis and Security Review")
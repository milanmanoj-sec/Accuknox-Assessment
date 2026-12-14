import json
from datetime import datetime

try:
    with open("config.json", "r") as file:
        configuration = json.load(file)

except FileNotFoundError:
    print("Error: config.json was not found.")
    exit()

except json.JSONDecodeError:
    print("Error: Invalid JSON in config.json.")
    exit()

required_keys = [
    "firewall_enabled",
    "antivirus_enabled",
    "automatic_updates",
    "password_min_length",
    "guest_account_enabled"
]

for key in required_keys:
    if key not in configuration:
        print("Error: Missing setting:", key)
        exit()

def check_firewall(configuration):
    if configuration["firewall_enabled"]:
        return "PASS - Firewall is enabled"
    else:
        return "FAIL - Firewall is disabled | Severity: HIGH | Recommendation: Enable the firewall"

def check_antivirus(configuration):
    if configuration["antivirus_enabled"]:
        return "PASS - Antivirus is enabled"
    else:
        return "FAIL - Antivirus is disabled | Severity: HIGH | Recommendation: Enable antivirus protection"

def check_updates(configuration):
    if configuration["automatic_updates"]:
        return "PASS - Automatic updates are enabled"
    else:
        return "FAIL - Automatic updates are disabled | Severity: MEDIUM | Recommendation: Enable automatic updates"

def check_password(configuration):
    if configuration["password_min_length"] >= 12:
        return "PASS - Password length requirement is satisfied"
    else:
        return "FAIL - Password length is below 12 | Severity: MEDIUM | Recommendation: Set minimum length to 12 characters"

def check_guest_account(configuration):
    if not configuration["guest_account_enabled"]:
        return "PASS - Guest account is disabled"
    else:
        return "FAIL - Guest account is enabled | Severity: HIGH | Recommendation: Disable the guest account"

def run_audit(configuration):
    findings = [
        check_firewall(configuration),
        check_antivirus(configuration),
        check_updates(configuration),
        check_password(configuration),
        check_guest_account(configuration)
    ]

    return findings

def generate_summary(findings):
    passed = 0
    failed = 0
    high = 0
    medium = 0

    for result in findings:

        if result.startswith("PASS"):
            passed += 1
        else:
            failed += 1

        if "Severity: HIGH" in result:
            high += 1

        if "Severity: MEDIUM" in result:
            medium += 1

    if failed == 0:
        assessment = "SECURE"
    elif failed <= 2:
        assessment = "NEEDS IMPROVEMENT"
    else:
        assessment = "HIGH RISK"

    print("\n===== SECURITY AUDIT SUMMARY =====")
    print("Total Checks:", len(findings))
    print("Passed:", passed)
    print("Failed:", failed)
    print("Overall Assessment:", assessment)
    print("High Severity Issues:", high)
    print("Medium Severity Issues:", medium)

    return passed, failed, high, medium, assessment

def save_report(findings, summary):

    passed, failed, high, medium, assessment = summary

    try:
        with open("audit_report.txt", "w") as report:

            report.write("===== SECURITY AUDIT REPORT =====\n\n")
            report.write("Audit Date: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n\n")

            report.write("SECURITY CHECK DETAILS:\n\n")

            for result in findings:
                report.write(result + "\n")

            report.write("\n===== AUDIT SUMMARY =====\n")
            report.write("Total Checks: " + str(len(findings)) + "\n")
            report.write("Passed: " + str(passed) + "\n")
            report.write("Failed: " + str(failed) + "\n")
            report.write("Overall Assessment: " + assessment + "\n")
            report.write("High Severity Issues: " + str(high) + "\n")
            report.write("Medium Severity Issues: " + str(medium) + "\n")

        print("\nReport saved successfully.")

    except OSError:
        print("Error: Could not save audit report.")

audit_results = run_audit(configuration)

print("\nAudit Results:")
for result in audit_results:
    print(result)

summary = generate_summary(audit_results)
save_report(audit_results, summary)
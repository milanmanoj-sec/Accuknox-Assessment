# Security Configuration Auditor

## Introduction

This project is a Python-based security configuration auditing tool. It evaluates predefined security settings from a JSON configuration file, identifies potential security issues, provides recommendations and generates a security audit report.

The application performs five security checks using the supplied configuration data.

## Security Checks

The application evaluates the following settings:

1. **Firewall:** Checks whether the firewall is enabled.
2. **Antivirus:** Checks whether antivirus protection is enabled.
3. **Automatic Updates:** Checks whether automatic updates are enabled.
4. **Password Length:** Checks whether the minimum password length is at least 12 characters.
5. **Guest Account:** Checks whether the guest account is disabled.

Each check returns a PASS or FAIL result. Failed checks include a severity level and a recommendation.

## Technologies Used

- Python – Application logic.
- JSON – Reads security configuration settings.
- Datetime – Adds the audit date and time to the report.
- VS Code – Development environment.

## How the Application Works

1. Loads security configuration settings from `config.json`.
2. Checks whether the required configuration keys are available.
3. Runs five individual security checks using separate Python functions.
4. Displays the results of each check.
5. Calculates the total number of passed and failed checks.
6. Counts high and medium severity issues.
7. Determines an overall assessment based on the number of failed checks.
8. Generates and saves the results in `audit_report.txt`.

## Overall Assessment

The application uses the following simplified classification:

- **SECURE:** All five checks pass.
- **NEEDS IMPROVEMENT:** One or two checks fail.
- **HIGH RISK:** More than two checks fail.

These classifications are project-defined rules.

## Testing and Results

The application was tested using the supplied configuration:

| Security Setting | Configuration | Result |
|---|---|---|
| Firewall | Disabled | FAIL – HIGH |
| Antivirus | Enabled | PASS |
| Automatic Updates | Disabled | FAIL – MEDIUM |
| Minimum Password Length | 8 | FAIL – MEDIUM |
| Guest Account | Enabled | FAIL – HIGH |

**Audit Summary:**

- Total checks: 5
- Passed: 1
- Failed: 4
- High severity issues: 2
- Medium severity issues: 2
- Overall assessment: HIGH RISK

The application also includes handling for a missing configuration file, invalid JSON and report-writing errors.

## Project Structure

```text
Security-Configuration-Auditor/
├── security_auditor.py
├── config.json
├── audit_report.txt
└── README.md
```


## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/milanmanoj-sec/Accuknox-Assessment.git
```

### 2. Navigate to the project directory

```bash
cd Accuknox-Assessment/Security-Configuration-Auditor
```

### 3. Run the application

```bash
python security_auditor.py
```

The application reads `config.json`, performs the security checks, displays the audit results and generates `audit_report.txt`.

## Requirements

- Python 3.x
- No additional Python packages are required. The application uses Python's built-in modules.

1. Open the project folder in VS Code.
2. Open the terminal in the project directory.
3. Execute:

```bash
python security_auditor.py
```

The application reads `config.json`, performs the security checks, displays the audit results and generates `audit_report.txt`.

## Limitations

- The application evaluates configuration values supplied through a JSON file.
- It does not directly inspect actual operating system security settings.
- It does not automatically modify or remediate system configurations.
- Severity levels and overall risk classifications are simplified project-defined rules.

## Conclusion

This project demonstrates the use of Python functions, JSON file handling, conditional statements, exception handling and report generation to perform basic security configuration assessments.
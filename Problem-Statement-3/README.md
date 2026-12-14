Problem Statement 3 – Security Research Project

Project: Omarchy Security Research

Project Type: Source Code Security Assessment / Bug Bounty Research

Project Overview

This project documents my security research and source-code assessment of Omarchy. The investigation involved analysing the codebase, tracing application behaviour, identifying potential security weaknesses and documenting the technical findings.

Research Report

The complete security research report is available here:
[View Omarchy Security Research Report](https://drive.google.com/file/d/1pMIai2IMGRi73h_2EMoxkEnJa4z0p9ux/view)

Why Was This Project Difficult?

1. This was one of my first bug bounty investigations, so understanding how things which i practiced in lab environments work in real-life was challenging.
2. Investigating the potential vulnerability required analysing a large source codebase, tracing the notification mechanism to command execution and understanding the security implications of missing sender authentication.
3. Validating the potential impact was challenging because I didn't have a running Omarchy environment, requiring me to rely on source-code analysis and targeted Node.js testing while carefully assessing the limitations of my findings.
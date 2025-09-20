# PR Review Agent

## Purpose
AI-powered Pull Request Review Agent that can review PRs across GitHub (extensible to GitLab/Bitbucket).

## How to Run
1. Install dependencies:
pip install -r requirements.txt

2. Run backend:


python backend/main.txt


## Features
- Fetch PR diff from GitHub
- Parse changed lines
- Analyze for TODOs or debug prints
- Generate human-readable suggestions

## Notes
- All `.txt` files contain Python code; rename to `.py` to run normally.
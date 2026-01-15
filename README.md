# Automated Recruiter – MERN Talent Finder

## 📌 Assignment Overview

**Project Name:** The Automated Recruiter
**Objective:** Build a Python-based system that identifies the most suitable MERN Stack developers from a target company's LinkedIn employee data using automation and AI.

**Target Company:** GoHype Media
**LinkedIn Page:** [https://in.linkedin.com/company/gohypemedia](https://in.linkedin.com/company/gohypemedia)

---

## 🧠 Problem Statement (In Simple Terms)

Recruiters often spend a lot of time manually reviewing profiles to find suitable developers. This project automates that process by:

1. Collecting employee data from LinkedIn
2. Filtering and ranking candidates using AI based on MERN Stack relevance
3. Producing clean, recruiter-friendly output

---

## 🏗️ Project Architecture

```
automated_recruiter/
│
├── scraper.py          # LinkedIn data collection (Selenium)
├── ai_recruiter.py     # AI-based candidate analysis (OpenAI)
├── main.py             # Application entry point
├── mock_employees.json # Fallback data if scraping is blocked
├── output.csv          # Final ranked candidates
├── requirements.txt    # Python dependencies
├── .env                # Environment variables (API key)
└── README.md           # Project documentation
```

---

## 🔹 Step 1: Data Collection (LinkedIn Scraping)

### Approach

* Selenium is used to open the target company's **People** tab on LinkedIn.
* Manual login is supported to avoid LinkedIn's bot detection mechanisms.
* Only limited public information is accessed:

  * Name
  * Job Title / Headline
  * Profile URL (if available)

### Ethical & Practical Considerations

* LinkedIn has strong anti-scraping protections.
* This project avoids aggressive scraping and supports **manual login sessions**.
* Data extraction is intentionally limited to demonstrate technical capability.

### Fallback Strategy (Important)

If LinkedIn blocks scraping during development or evaluation:

* A `mock_employees.json` file is used.
* This ensures that the AI filtering logic (Step 2) can still be demonstrated.

This approach was intentionally designed to balance **real-world constraints** with **functional reliability**.

---

## 🔹 Step 2: AI-Based Candidate Filtering

### AI Integration

* OpenAI API (GPT-4o-mini) is used as an **AI Recruiter**.
* The model analyzes each candidate's title and provides:

  * A short reasoning for MERN Stack suitability

### MERN Stack Evaluation Criteria

Candidates are evaluated based on the presence of:

* React
* Node.js
* MongoDB
* Express.js

### Scoring Logic

* A transparent, rule-based scoring system assigns a score (0–100).
* AI is used **only for reasoning**, ensuring explainability and control.

This hybrid approach keeps the system:

* Explainable
* Reliable
* Interview-friendly

---

## 📤 Output

### Console Output

Clean, readable output for developers:

```
==============================
Name        : Rahul Verma
Title       : Full Stack Developer | React | Node.js | MongoDB
Match Score : 80 / 100
Reason      : Strong MERN stack experience with frontend and backend technologies.
==============================
```

### CSV Output (`output.csv`)

Recruiter-friendly format suitable for Excel or Google Sheets:

| name | title | match_score | reasoning |
| ---- | ----- | ----------- | --------- |

---

## ⚙️ Setup & Usage

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file:

```
OPENAI_API_KEY=your_openai_api_key
```

### 3. Run the Project

```bash
python main.py
```

---

## 🧪 Challenges Faced & Solutions

### LinkedIn Anti-Scraping Measures

* **Challenge:** Login walls, CAPTCHA, and bot detection
* **Solution:** Manual login support + mock data fallback

### OpenAI API Changes

* **Challenge:** Deprecated ChatCompletion API
* **Solution:** Migrated to the new OpenAI client-based SDK

---




**Author:** Guddu Kumar
**Role:** Python Developer

# 🚀 GROWW App Review Insight Analyzer — Detailed Architecture

## 📋 Project Overview

**Problem Statement:** Turn recent Play Store reviews of the GROWW app into a one-page weekly pulse containing top themes, real user quotes, and action ideas, delivered via email.

| Item | Detail |
|---|---|
| **Product** | GROWW (Play Store: `com.groww.investments`) |
| **LLM** | Groq (model: `llama-3.3-70b-versatile`) |
| **Output** | Weekly one-page pulse note + draft email |
| **Data Window** | Last 8 weeks of Play Store reviews |
| **Privacy** | No PII (Personally Identifiable Information) in any output |

---

## 🏗️ High-Level Architecture Flow

1. **Phase 1: Data Acquisition** → Scrape reviews from the Play Store.
2. **Phase 2: Data Processing & PII Scrubbing** → Clean data and remove PII.
3. **Phase 3: Theme Engine** → Use Groq LLM to identify themes and group reviews.
4. **Phase 4: Note Generator** → Synthesize insights, select quotes, and generate action ideas.
5. **Phase 5: Email Delivery** → Format and send the weekly pulse via email.
6. **Phase 6: Web UI Dashboard** → Interactive interface to trigger pipeline, view pulse, and send emails.

---

## 📁 Recommended Project File Structure

```text
App-review-insight-analyzer/
├── .env                            # Environment variables (API keys, email credentials)
├── .gitignore                      # Ignore .env, data folders, pycache
├── README.md                       # Project documentation
├── requirements.txt                # Python dependencies
├── config.py                       # Centralized configuration loader
│
├── Phase_1_Data_Acquisition/
│   ├── scraper.py                  # Play Store scraping logic
│   └── data/
│       └── raw_reviews.json        # Raw scraped data
│
├── Phase_2_Data_Processing/
│   ├── cleaner.py                  # Deduplication, normalization, date filtering
│   ├── pii_scrubber.py             # Regex + LLM PII removal
│   └── data/
│       └── cleaned_reviews.json    # Cleaned, PII-free data
│
├── Phase_3_Theme_Engine/
│   ├── theme_generator.py          # LLM prompt to discover themes
│   ├── review_grouper.py           # LLM prompt to assign reviews to themes
│   └── data/
│       └── themed_reviews.json     # Grouped reviews
│
├── Phase_4_Note_Generator/
│   ├── note_builder.py             # Assembles the weekly note
│   ├── quote_selector.py           # Logic to pick top quotes
│   └── output/
│       └── weekly_pulse.md         # Generated markdown note
│
├── Phase_5_Email_Delivery/
│   ├── email_drafter.py            # Formats email (HTML/Text)
│   └── email_sender.py             # SMTP sending logic
│
├── Phase_6_Web_UI/
│   └── app.py                      # Streamlit dashboard to view/trigger workflows
│
├── main.py                         # Orchestrator script to run all phases
└── scheduler.py                    # Weekly automated pipeline scheduler

```

---

## 🔧 Technology Stack

- **Python 3.10+**
- **Scraping:** `google-play-scraper` (handles Play Store API and pagination natively).
- **Data Manipulation:** `pandas`, `json`, `datetime`, `re` (regex).
- **LLM Integration:** `groq` Python SDK. Model: `llama-3.3-70b-versatile` (fast, capable for classification and extraction).
- **Email:** `smtplib`, `email.message` (built-in Python libraries).
- **Web UI:** `streamlit` (for rapid dashboard creation).
- **Environment Management:** `python-dotenv`.
- **Automation:** `schedule` (for time-based weekly executions).


---

## 🔍 Detailed Phase Specifications

### Phase 1: Data Acquisition Pipeline
**Goal:** Scrape the last 8 weeks of GROWW reviews.
- **Tool:** `google-play-scraper`
- **Process:**
  - Initialize the scraper with the app ID `com.groww.investments`.
  - Fetch reviews sorted by `NEWEST`.
  - Fetch up to 1000 reviews.

  - Extract only necessary fields: `reviewId`, `score` (rating), `content` (text), `at` (date). **Explicitly ignore** `userName` and `userImage` to start PII mitigation early.
  - Save to `Phase_1_Data_Acquisition/data/raw_reviews.json`.

### Phase 2: Data Processing & PII Scrubbing
**Goal:** Clean text and ensure ZERO Personally Identifiable Information.
- **Process:**
  - **Deduplication:** Remove any duplicate reviews based on `reviewId`.
  - **Filtering:** Strictly drop any reviews outside the 8-week window.
  - **PII Scrubbing (Multi-layer):**
    1.  **Regex Pass:** Use regular expressions to redact phone numbers, email addresses, and apparent account IDs (e.g., replacing them with `[REDACTED_PHONE]`, `[REDACTED_EMAIL]`).
    2.  **LLM Pass (Optional/Fallback):** If high confidence is needed, run a fast LLM pass to identify and redact names. Given the scale, Regex is preferred for cost/speed.
  - Save to `Phase_2_Data_Processing/data/cleaned_reviews.json`.

### Phase 3: Theme Engine (Groq LLM)
**Goal:** Discover top themes and group reviews.
- **Process:**
  - **Step 3A (Theme Discovery):** 
    - Randomly sample ~200 diverse reviews (mix of 1 to 5 stars).
    - Send to Groq LLM with a prompt: *"Analyze these app reviews and identify 3 to 5 distinct, high-level themes (e.g., 'App Crashes', 'Customer Support', 'Feature Requests'). Return ONLY a JSON list of themes."*
  - **Step 3B (Review Grouping):**
    - Take the generated themes.
    - Process all cleaned reviews in batches (e.g., 50 at a time).
    - Prompt Groq LLM: *"Given these themes: [Themes], assign each of the following reviews to the most appropriate theme. Return JSON format."*
  - Aggregate the grouped data and save to `Phase_3_Theme_Engine/data/themed_reviews.json`.

### Phase 4: Note Generator
**Goal:** Synthesize the weekly pulse markdown.
- **Process:**
  - **Theme Ranking:** Rank themes based on the volume of reviews in each group. Select the top 3.
  - **Quote Selection:** For the top 3 themes, select 1 representative quote. Prefer quotes of medium length (50-200 characters) that are articulate.
  - **Action Ideas Generation:** Pass the top 3 themes and their sample quotes to Groq LLM. Prompt: *"Based on these user complaints/themes, suggest 3 actionable ideas for the product/growth team."*
  - **Formatting:** Compile the statistics (total reviews, top 3 themes), the 3 selected quotes, and the 3 action ideas into a structured Markdown document.
  - Save to `Phase_4_Note_Generator/output/weekly_pulse.md`.

### Phase 5: Email Draft & Delivery
**Goal:** Send the weekly pulse to the stakeholder's inbox.
- **Process:**
  - Read `weekly_pulse.md`.
  - Convert the Markdown to HTML for better email rendering (optional, or send as plain text/markdown).
  - Use `smtplib` to connect to an SMTP server (e.g., Gmail SMTP).
  - Construct the `EmailMessage` with Subject: *"GROWW Weekly Pulse [Date Range]"*.
  - Use an App Password (for Gmail) loaded from `.env` to authenticate.
  - Send the email to the designated alias.

### Phase 6: Web UI Dashboard
**Goal:** Provide a user-friendly interface to trigger generation and email.
- **Tool:** `streamlit`
- **Process:**
  - Create a web dashboard with a "Generate Pulse" button to trigger the pipeline (Phases 1-4).
  - Display real-time progress (scraping, scrubbing, generating themes).
  - Render the generated `weekly_pulse.md` directly in the UI for review.
  - Provide a "Send Email" button to trigger Phase 5 manually, allowing review before dispatch.

### Phase 7: Automated Scheduler
**Goal:** Automatically run the entire pipeline and send the pulse every week.
- **Tool:** `schedule` library.
- **Process:**
  - Setup a background runner (`scheduler.py`) that monitors the time.
  - Trigger the full pipeline orchestrator (`main.py --phase 0`) weekly at **3:35 PM IST**.
  - Deliver the weekly pulse report directly to the fixed stakeholder email (`suvadeepd8@gmail.com`) as "Suvadeep".

---

## 🔒 Security & Privacy Considerations
1.  **No PII Policy:** The `userName` is dropped at the scraper level. Regex scrubbing ensures accidental PII in the review body is redacted.
2.  **Secret Management:** API keys (Groq) and Email Passwords will NEVER be hardcoded. They reside in `.env`.
3.  **Data Retention:** Raw and intermediate JSON files can be configured to auto-delete after the email is sent, keeping the environment clean.

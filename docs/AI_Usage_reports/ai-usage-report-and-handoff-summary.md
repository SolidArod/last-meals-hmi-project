# AI Usage Report & Project Handoff Summary

**Project:** Last Meals — HMI Design Project WS 2026/27 (Hochschule Darmstadt, FB EIT) **Last Updated:** 2026-12-17

---

## 1. AI Documentation Table (For Final Report)

*General tooling questions (Windows Git cloning, `requirements.txt` check, GitHub Projects template advice) were explicitly excluded per user request.*

| \# | Date | Step / Task | AI Tool Used | Short Summary of Prompt | Result of the AI | Own Change / Review Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2026-12-17 | Project Setup & App Mockup Skeleton (Task 3) | Gemini | Set up collaboration environment (GitHub + Kanban) and create a mobile-shaped Python Tkinter starter script for the *Last Meals* recipe app concept. | Provided repository folder structure, GitHub Projects sprint milestone plan, and a 3-screen mobile-proportioned (`390x844`) Tkinter starter script (`app/main.py`). | Pending user review and customization. |
| 2 | 2026-12-17 | Documentation Templates (`docs/`) | Gemini | Generate `_template.md` files for `Requirements`, `Test_Cases`, and `Use_Cases` folders plus a live `AI_usage_report.md` with an AI handoff summary. | Created empty/placeholder Markdown templates aligned with `HMI_DesignProject_WS26-27.pdf` requirements and initialized this report/handoff file. | Pending commit to GitHub. |

---

## 2. Project Handoff Summary (For Another AI Picking Up This Project)

### Core Concept

* **App Name:** *Last Meals*
* **Niche:** TikTok cooking/recipe app targeting videos using the *"You have to try this recipe before you die"* hook.
* **Key Features:** Save recipes, embed/link TikTok video as tutorial, generate grocery lists, credit original creators when reposting, verified user checkmarks, and community "5-star Michelin" reviews to distinguish good from bad recipes/influencers.
* **Target Users / Actors:** Recipe Searcher, TikTok Creator, and App Moderator (grants verification badges). Any user can be a creator or searcher.

### Course Constraints (`HMI_DesignProject_WS26-27.pdf`)

* **No AI inside the app itself.** AI is only used during development and must be documented.
* **Tech Stack:** Python (`Tkinter`) mobile-shaped desktop window (`390x844`), runnable via a single-line command (`python app/main.py`), with a `requirements.txt` file.
* **Key Deadlines:**
  * Video due: **30.01.2027 (noon)**
  * Final lecture (video showcase): **03.02.2027**
  * Final submission (Moodle): **06.02.2027 (noon)**
* **Required Deliverables:** 1 PDF report (Tasks 1–6 + AI usage overview), 1 promo video (60–90s), runnable app folder. All file names must include team member last names.

### Current Repository State

```text
last-meals-hmi-project/
├── app/
│   └── main.py                         # Mobile-shaped Tkinter starter (3 screens)
├── docs/
│   ├── assignment_description/         # Contains HMI_DesignProject_WS26-27.pdf (ignore)
│   ├── Requirements/_template.md       # Task 1 template
│   ├── Use_Cases/_template.md          # Task 2 template
│   ├── Test_Cases/_template.md         # Task 4 template
│   └── AI_Usage_reports/
│       └── AI_usage_report.md          # THIS FILE (keep updated every turn)
├── requirements.txt
└── README.md
```

### Collaboration Rules for Any AI Working on This Project

1. Maintain and update `docs/AI_Usage_reports/AI_usage_report.md` in every response when generating project content.
2. Only log items the user wants included (exclude general tooling Q&A if requested).
3. Never put AI features inside the *Last Meals* app mockup.
4. Preserve user ownership—mark AI outputs as pending review in the **Own Change / Review Status** column.
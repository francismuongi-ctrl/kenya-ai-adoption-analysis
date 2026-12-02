# 🇰🇪 AI Tool Adoption in Kenya (2022–2026)

A data analysis project examining the adoption scale, platform preferences, use cases, and historical growth of generative AI tools in Kenya from November 2022 to December 2026.

## 📌 Project Motivation & Objectives
I undertook this project to move past general hype and establish empirical evidence on how Kenyans interact with generative AI, focusing on three core goals:
1. **Adoption & Market Leaders:** Establish whether Kenyans actively use AI tools and identify which platforms lead the market.
2. **Drivers of Preference:** Uncover why specific tools outperform others locally (mobile-first access, WhatsApp/Android integration, free tiers, and freelancing workflows).
3. **Longitudinal Comparison (2022–2026):** Track how AI usage has evolved from late 2022 through December 2026.

## 📊 Key Findings (December 2026)
* **ChatGPT Leads the Market:** Ranks #1 with **17.19M** estimated monthly users (27.9% share of cumulative tool sessions), driven by strong brand recognition, a generous free tier, and widespread use in education and digital freelancing.
* **Built-In Ecosystems Win Volume:** **Meta AI (13.55M)** and **Google Gemini (11.73M)** hold #2 and #3 due to zero-download friction inside WhatsApp, Instagram, and Android devices.
* **Specialized Tools Serve Niche Workflows:** **Grok (6.47M)** thrives on real-time X (KOT) news commentary, while **Claude (4.85M)**, **Microsoft Copilot (4.04M)**, and **DeepSeek (3.84M)** serve developers, corporate teams, and data analysts.

![December 2026 AI Tool Rankings in Kenya](output/december_2026_rankings.png)

## 📂 Folder Structure
* `data/` — Raw CSV dataset (`kenya_ai_users_and_tools_report_2026-v2.csv`)
* `notebooks/` — Jupyter Notebook exploration (`ai-user.ipynb`)
* `src/` — Python visualization script (`analyze_ai_adoption.py`)
* `output/` — Generated high-resolution PNG visualization (`december_2026_rankings.png`)
* `report/` — Full Word report (`Kenya_AI_Adoption_Report_2026.docx`)

## 🚀 How to Run Locally
```bash
pip install -r requirements.txt
python src/analyze_ai_adoption.py
```

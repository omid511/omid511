<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:1e3a8a,100:0ea5e9&height=210&section=header&text=Omid%20Mohebkhani&fontSize=46&fontColor=f8fafc&fontAlignY=38&desc=AI%20Engineer%20%C2%B7%20Data%20Scientist%20%C2%B7%20Production%20LLMs%20%26%20Applied%20ML&descSize=17&descAlignY=60&animation=fadeIn" />
  <source media="(prefers-color-scheme: light)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,55:1d4ed8,100:0284c7&height=210&section=header&text=Omid%20Mohebkhani&fontSize=46&fontColor=ffffff&fontAlignY=38&desc=AI%20Engineer%20%C2%B7%20Data%20Scientist%20%C2%B7%20Production%20LLMs%20%26%20Applied%20ML&descSize=17&descAlignY=60&animation=fadeIn" />
  <img alt="Omid Mohebkhani — AI Engineer & Data Scientist" src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:1e3a8a,100:0ea5e9&height=210&section=header&text=Omid%20Mohebkhani&fontSize=46&fontColor=f8fafc&fontAlignY=38&desc=AI%20Engineer%20%C2%B7%20Data%20Scientist%20%C2%B7%20Production%20LLMs%20%26%20Applied%20ML&descSize=17&descAlignY=60&animation=fadeIn" width="100%" />
</picture>

<a href="https://www.linkedin.com/in/omid-mohebkhani/">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=17&duration=3200&pause=900&color=38BDF8&center=true&vCenter=true&width=720&lines=Production+LLM+Systems+%C2%B7+Hybrid+RAG+%C2%B7+AI+Agents;Applied+Data+Science+%C2%B7+Causal+Inference+%C2%B7+Decision+ML;Leading+AI+Engineering+at+AIRA+%C2%B7+M.Sc.+Data+Science" alt="Typing SVG" />
</a>

<p>
  <a href="https://www.linkedin.com/in/omid-mohebkhani/">
    <img src="https://img.shields.io/badge/LinkedIn-Omid%20Mohebkhani-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="https://huggingface.co/omid5">
    <img src="https://img.shields.io/badge/Hugging%20Face-omid5-FFD21E?style=for-the-badge&logo=huggingface&logoColor=000000" alt="Hugging Face" />
  </a>
  <a href="https://github.com/omid511?tab=repositories">
    <img src="https://img.shields.io/badge/Repositories-omid511-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repositories" />
  </a>
</p>

</div>

---

### About Me

I design and ship **production AI systems and decision-grade data science**—taking models from research prototypes to observable, evaluated, cost-controlled software.

- **AI Engineering Lead at AIRA** — architecting production backends (`FastAPI`, `Celery`, `Redis`, `PostgreSQL`, `MinIO`) with full observability (`Prometheus`, `Grafana`, `Loki`, `Tempo`), bilingual hybrid RAG pipelines, multi-engine OCR, STT/TTS services, and quota-resilient LLM routing.
- **M.Sc. in Data Science (Tarbiat Modares University)** — focused on applied machine learning, calibrated risk modeling, experimentation (A/B testing & CUPED), and causal uplift for business decisions.
- **Engineering Philosophy** — every AI or ML system I build ships with offline evaluation suites, strict schema/refusal contracts, human-in-the-loop verification where errors are costly, and clear unit economics.

---

### Featured Projects

#### AI Engineering & LLM Systems

| Project | What It Solves | Stack & Proof |
| :--- | :--- | :--- |
| **[cite-rag](https://github.com/omid511/cite-rag)** | Production hybrid RAG engine (SQLite FTS5 + dense RRF + reranking, incremental CRUD, strict refusal gate) — **100% Recall@1, 100% citation groundedness & 100% refusal accuracy** across 38-question ablation (`7.1ms` p50) | `Python` `FastAPI` `SQLite FTS5` `Docker CI/CD` |
| **[pdf-extract-qa](https://github.com/omid511/pdf-extract-qa)** | Client-ready PDF extraction pipeline with tiered native/OCR/VLM routing, math validators & human QA UI — **100% Field F1 & 75% cost reduction** (`$3` vs `$12`/1k docs) with 0 silent bad auto-approvals | `Python` `FastAPI` `Pydantic v2` `Tesseract` `Docker CI/CD` |
| **[qwen3-1.7b-finetune-customer-support](https://github.com/omid511/qwen3-1.7b-finetune-customer-support)** | Reproducible QLoRA / DoRA fine-tuning pipeline for Qwen3-1.7B customer support with published Hugging Face model | `PyTorch` `TRL` `PEFT` `QLoRA` `HF Hub` |
| **[ig-sync](https://github.com/omid511/ig-sync)** | Local-first multimodal pipeline turning saved reels & playlists into a searchable knowledge graph and reviewable agent skills (**35/35** tests) | `Python` `Chrome CDP` `Knowledge Graph` `LLM` |
| **[codex-agent-orchestration](https://github.com/omid511/codex-agent-orchestration)** | Token-efficient multi-tier agent hierarchy for background coding tasks, code review, and cost-aware model routing | `Python` `Multi-Agent` `Eval` `Orchestration` |

#### Data Science & Decision Systems

| Project | What It Solves | Stack & Proof |
| :--- | :--- | :--- |
| **[saas-churn-roi](https://github.com/omid511/saas-churn-roi)** | SaaS churn & retention ROI engine (DuckDB point-in-time mart, calibrated LightGBM, TreeSHAP, HiGHS MILP optimizer) — **0.946 ROC-AUC (`0.014` ECE) & `11.44×` realized ROI** (`$999k` net ARR, `+20.7%` vs top-K risk) | `Python` `DuckDB` `LightGBM` `SHAP` `Docker CI/CD` |
| **[ab-causal-bench](https://github.com/omid511/ab-causal-bench)** | Production A/B testing, CUPED & causal uplift workbench — **58.1% variance reduction (2.38× ESS)**, sequential peeking guardrails (`19.2% → 5.4%` Type-I), and **DR-Learner Qini +0.985** (`99.9%` sleeping-dog avoidance) | `Python` `DuckDB` `SciPy` `LightGBM` `Docker CI/CD` |
| **[operations-queue-triage](https://github.com/omid511/operations-queue-triage)** | Explainable operations queue triage with replay-safe SLA snapshots, auditable decision trails, and interactive Streamlit demo | `Python` `Streamlit` `SLA Analytics` `CI` |
| **[ultimate-cars-preprocessing](https://github.com/omid511/ultimate-cars-preprocessing)** | Typed data cleaning & unit-normalization pipeline + reproducible EDA notebook for messy automotive specifications | `Python` `Pandas` `Jupyter` `Pytest` |

#### Client Web & Workflow Products

| Project | What It Solves | Stack & Proof |
| :--- | :--- | :--- |
| **[inquiry-desk](https://github.com/omid511/inquiry-desk)** | Review-first AI inquiry triage workspace with structured extraction, approval workflows, audit history, and live Vercel demo | `TypeScript` `Next.js` `Supabase` `HITL` |
| **[maintenance-ops-desk](https://github.com/omid511/maintenance-ops-desk)** | Role-aware maintenance operations desk with auditable lifecycle transitions, tenant/landlord workflows, and live Vercel demo | `TypeScript` `Next.js` `PostgreSQL` `CI` |
| **[bubblepaw](https://github.com/omid511/bubblepaw)** | Mobile-first local business site for South Austin mobile dog grooming with interactive pricing & WCAG AA design | `TypeScript` `Next.js 16` `Tailwind v4` `Framer Motion` |

---

### Core Stack

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,pytorch,fastapi,postgres,redis,docker,ts,nextjs,linux,git,githubactions,prometheus,grafana&theme=dark&perline=13" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=py,pytorch,fastapi,postgres,redis,docker,ts,nextjs,linux,git,githubactions,prometheus,grafana&theme=light&perline=13" />
  <img alt="Core Tech Stack" src="https://skillicons.dev/icons?i=py,pytorch,fastapi,postgres,redis,docker,ts,nextjs,linux,git,githubactions,prometheus,grafana&theme=dark&perline=13" />
</picture>

</div>

- **AI / LLMs:** Hybrid RAG (BM25 + Dense + RRF + Reranking), Structured Extraction, AI Agents, QLoRA/PEFT Fine-Tuning, Evaluation Harnesses, OCR & Speech (STT/TTS)
- **Data Science & ML:** LightGBM / XGBoost, Scikit-learn, PyTorch, DuckDB, Pandas, SHAP, Probability Calibration, A/B Testing, CUPED, Causal Uplift (CATE)
- **Production & MLOps:** FastAPI, Celery, Redis, PostgreSQL / pgvector, Docker, GitHub Actions CI, Prometheus, Grafana, Loki, Tempo

---

### GitHub Activity

<div align="center">

<!-- Auto-generated daily by vn7n24fzkq/github-profile-summary-cards (committed to repo — no rate-limit downtime) -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile-summary-card-output/github_dark/0-profile-details.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./profile-summary-card-output/default/0-profile-details.svg" />
  <img alt="GitHub Profile Details" src="./profile-summary-card-output/github_dark/0-profile-details.svg" width="96%" />
</picture>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./profile-summary-card-output/github_dark/3-stats.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./profile-summary-card-output/default/3-stats.svg" />
    <img alt="GitHub Stats" src="./profile-summary-card-output/github_dark/3-stats.svg" width="47%" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./profile-summary-card-output/github_dark/1-repos-per-language.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./profile-summary-card-output/default/1-repos-per-language.svg" />
    <img alt="Top Languages" src="./profile-summary-card-output/github_dark/1-repos-per-language.svg" width="47%" />
  </picture>
</p>

<!-- Contribution streak -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=omid511&theme=github-dark-blue&hide_border=true&border_radius=8" />
  <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com?user=omid511&theme=default&hide_border=true&border_radius=8" />
  <img alt="GitHub Streak" src="https://streak-stats.demolab.com?user=omid511&theme=github-dark-blue&hide_border=true&border_radius=8" width="55%" />
</picture>

<br />

<!-- Auto-generated daily by Platane/snk on the `output` branch -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/omid511/omid511/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/omid511/omid511/output/github-contribution-grid-snake.svg" />
  <img alt="GitHub Contribution Snake" src="https://raw.githubusercontent.com/omid511/omid511/output/github-contribution-grid-snake-dark.svg" width="96%" />
</picture>

</div>

---

<div align="center">

<sub>Open to senior AI Engineer / Applied Data Scientist roles and high-impact freelance AI/ML systems engagements.</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:0ea5e9,50:1e3a8a,100:0d1117&height=90&section=footer" />
  <source media="(prefers-color-scheme: light)" srcset="https://capsule-render.vercel.app/api?type=waving&color=0:0284c7,55:1d4ed8,100:0f172a&height=90&section=footer" />
  <img alt="Footer wave" src="https://capsule-render.vercel.app/api?type=waving&color=0:0ea5e9,50:1e3a8a,100:0d1117&height=90&section=footer" width="100%" />
</picture>

</div>

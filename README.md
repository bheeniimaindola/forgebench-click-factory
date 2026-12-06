# ForgeBench Task Factory (Track 1 - Innodata AI Hackathon)

An automated task generation factory that analyzes Python codebases (`pallets/click`), extracts architectural seams, synthesizes isolated feature tasks, and outputs standard **Harbor v0.25.x** containerized task packages with 5-gate validation.

---

## 🏗️ Architecture

```
                       ┌────────────────────────────────┐
                       │   Target Repo (pallets/click)  │
                       └───────────────┬────────────────┘
                                       │
                                       ▼
                       ┌────────────────────────────────┐
                       │  Seam Mining & AST Analysis    │
                       └───────────────┬────────────────┘
                                       │
                                       ▼
                       ┌────────────────────────────────┐
                       │ Synthetic Task & Test Synthesizer│
                       └───────────────┬────────────────┘
                                       │
                                       ▼
                       ┌────────────────────────────────┐
                       │ Harbor Task Package Exporter   │
                       └───────────────┬────────────────┘
                                       │
                                       ▼
                       ┌────────────────────────────────┐
                       │  5-Gate Verification Harness   │
                       └────────────────────────────────┘
```

---

## 🚀 Quick Start

### 1. Requirements
* **Python**: `3.10+`
* **Docker Engine**: Installed and running
* **Harbor CLI**: `pip install harbor==0.25.1`
* **OpenAI API Key**: `export OPENAI_API_KEY="your-api-key"`

### 2. Execution Commands

```bash
# Clone the factory repository
git clone https://github.com/bheeniimaindola/forgebench-click-factory.git
cd forgebench-click-factory

# Install requirements
pip install -r requirements.txt

# Run Task Factory to generate 5 distinct tasks from pallets/click
python generate_tasks.py --repo pallets/click --commit 7ed23d8c11 --count 5 --output-dir ./generated_tasks

# Verify a generated Harbor task package with 5-Gate Validation
python verify_task.py --task-dir ./generated_tasks/click_task_01_confirm_default
```

---

## 🔬 5-Gate Verification Matrix

| Gate | Check Name | Expected Result | Harbor Command |
|---|---|---|---|
| **Gate 1** | Baseline (nop) Check | Reward = 0.0 (Feature test fails, regression test passes) | `harbor run -p <task_dir> -a nop -k 1` |
| **Gate 2** | Oracle (oracle) Check | Reward = 1.0 (All feature and regression tests pass) | `harbor run -p <task_dir> -a oracle -k 1` |
| **Gate 3** | Regression Isolation | 0 Regression Failures | Verified in Docker execution logs |
| **Gate 4** | Container Isolation | Clean Docker build | Standard Docker container validation |
| **Gate 5** | Mutation Check | Mutation Score = 100% | Synthesized deliberate fault check |

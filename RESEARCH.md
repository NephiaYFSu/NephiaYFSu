# Product research • reproduction and audit

[Executed notebook](Evidence.ipynb) · [Aggregate tables](results) · [Public tests](tests)

![Rank uncertainty and generalization benchmarks](results/overview.png)

## Review a decision

| Question | Evidence | Next decision |
|---|---|---|
| When does care become pressure? | [Selling Care](portfolio/pet-product-marketing/README.md) | Review substantiation before amplifying health messaging |
| Which tutorial needs motion? | [RedNote](portfolio/rednote-growth/README.md) | Run a format test within a task |
| Should profiles override preference controls? | [Marketplace](toolkits/growth-experiment-toolkit/real-data/digital-growth-2026/README.md) | Prioritize explicit control |
| Which customers merit a reminder? | [Lifecycle](toolkits/growth-experiment-toolkit/real-data/empirical-2026/README.md) | Measure incrementality with a holdout |
| Do buyers understand dock behavior? | [Pixel](portfolio/pixel-tablet/README.md) | Test capability comprehension |
| What does a false alarm cost? | [Evaluation lab](toolkits/growth-experiment-toolkit/README.md) | Choose a threshold before testing |

## Data flow

```mermaid
flowchart LR
  A[Authorized local input] --> B[Schema and unit checks]
  B --> C[Eligible capture or dated cohort]
  C --> D[Separate domain models]
  D --> E[Review aggregate tables]
  E --> F[Notebook and figures]
  G[Synthetic fixtures] --> H[Public CI]
```

## Run from the repository root

Use Python 3.12. Public checks use generated examples and published aggregates. Run interactive tools one at a time on localhost. No credentials are required.

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python -m lab pixel portfolio/pixel-tablet
python -m lab.figures
python toolkits/growth-experiment-toolkit/evaluation.py
python toolkits/growth-experiment-toolkit/real-data/analyze_public.py --out /tmp/benchmark-new
python -m streamlit run lab/dashboard.py --server.address localhost
python -m streamlit run lab/simulator.py --server.address localhost
python -m streamlit run portfolio/pixel-tablet/scenario.py --server.address localhost
```

Execute the notebook in a Python kernel from this directory. The cells consume only reviewed aggregates. The synthetic example prints to the console. The public email benchmark requires a new output directory.

### Optional local reruns with authorized data

Keep inputs, annotations, caches and trial data outside this repository. Set PRIVATE to an absolute directory. Use an empty local output folder and review all aggregates before publication. The Selling Care input is restricted. Its private archive holds source batches, adjudicated master, all field definitions, a reconciliation runner and historical outputs. Human inclusion decisions cannot be reconstructed by stacking raw batches.

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python -m lab care "$PRIVATE/Selling_Care_Master.csv" --out "$PRIVATE/out"
python -m streamlit run lab/dashboard.py --server.address localhost -- "$PRIVATE/Selling_Care_Master.csv"
python -m lab red "$PRIVATE/rednote_notes.csv" --out "$PRIVATE/out"
python -m lab market "$PRIVATE" --out "$PRIVATE/out"
python -m lab retail "$PRIVATE/online_retail_II.xlsx" --out "$PRIVATE/out"
```

The marketplace runner expects live_questionnaire.csv and author_profile.csv from KuaiLive-M3. See the project pages for data attribution and terms. RedNote research use follows FreshCrawl's terms. For the [UCI workbook](https://archive.ics.uci.edu/dataset/502/online+retail+ii), retain both worksheets. RedNote, retail, marketplace and ad inputs are never joined. Preserve original source versions for exact comparisons.

For a new blind RedNote draw, pass a fresh external CSV path as the third argument to lab.red.run. Treat all text as untrusted data and import as text without formula evaluation. Have two reviewers label each applicable task separately, resolve disagreement blind to engagement and evaluate predictions on the same IDs. Use lab.coding.agreement per binary code with unique paired rows. Keep its error cases local. Distinguish no evidence, missing text and abstention.

## Baselines and publication checklist

Public baseline ec183ec. The site and its 55-page portfolio PDF were checked without modifying either. Eight distinct repository paths on the site and eighteen in the PDF resolve against the checkout. This checks internal destinations, excluding third-party availability.

| Stage | Reproduction | Suggested synchronization after review |
|---|---|---|
| 1 | Candidate data agree cell by cell. Historical AI output matches the 98-row input. The older 97-row pilot is unresolved. Original RedNote format totals, common author columns and all four 2026 regression rows match numerically. | Keep PDF 108 × 165, 104 + 4 and 91. Label 154 as historical. Describe Hongguo as placement. Add negative joint-holdout R² beside the site's forest claim. |
| 2 | All original retail audit counts and KuaiLive user metrics match. No implementation for the site's .749 AUC located in the two repositories. | Keep .749 unverified until the original split is available. Label .727 as a new test. Preserve PDF user AUC .565 and distinguish joint .544. The site mentions Findex regional validation, while available aggregates support descriptive comparisons only. |
| 3 | Pixel listing means and 698 ratings agree. Five editorial sources are distinct from rating records. Public email counts reproduce the PDF contrasts and SRM. | Add conditional rating intervals. Keep the website ROC graphic schematic and separate SDT demonstrations from observed outcomes. |

**中文摘要**　六个专题均提供代码、证据边界和下一步决策。广告审核优先区分证据强度，内容与增长模型优先检验跨时间或跨人群泛化。模拟收益只用于实验预算。原始资料、逐行标签与分析错误案例留在受控环境。

## Verification record • 2026-12-14

- Stage 1 ran the five archived Node analyses, the master reconciliation, both original RedNote entry points and the new pipelines. RedNote predictions repeated with unchanged common metrics. Screening took place at the capture level and listing tests used grouped magnitudes.
- Stage 2 ran the original workbook audit, rebuilt 90-day cohorts, compared SQLite with pandas and repeated the original user split before the stricter feedback splits.
- Stage 3 ran the rating resamples, published email contrasts, seeded evaluation example and five notebook code cells. Local Streamlit tests cover all three interfaces and the synthetic filter flow. A separate local run checked the restricted dashboard.
- A clean Python 3.12 virtual environment installed requirements.txt and passed 38 tests. Public CI uses no private data. Checks included source-history credential patterns, an aggregate-output review and a scan of the public patch for long verbatim source fields and local paths. These checks do not certify every historical object as anonymous.

# Privacy-preserving data workflow

A research data engineering workflow for survey ingestion, coding harmonization, quality assurance and repeated-measures analysis.

```mermaid
flowchart TD
    A["Restricted survey exports"] --> B["Local ingestion and schema inspection"]
    B --> C["Validate file structure and record counts"]
    C --> D["Remove direct identifiers and minimize retained fields"]
    D --> E["Harmonize schemas while retaining original coding"]
    E --> F["Restricted wide-format staging"]
    F --> G["Reshape to repeated-choice long format"]
    F --> H["Quality and coding review"]
    G --> I{"Consent, scoring and eligibility verified?"}
    H --> I
    I -->|No| J["Hold for authorized review"]
    I -->|Yes| K["Private statistical analysis"]
    K --> L["Disclosure and permissions review"]
    L --> M["Only explicitly approved aggregate outputs"]
    N["Public portfolio"] --- O["Methods and workflow only"]
```

## Technical approach

- Inspect structured survey exports and preserve source provenance and coding metadata within restricted storage.
- Validate row counts and schema compatibility before pooling datasets.
- Minimize identifier and free-text exposure; keep pseudonymized records restricted because re-identification may remain possible.
- Separate raw values, harmonized variables, quality flags and derived outcomes.
- Preserve within-participant pairing when restructuring pre/post product-choice observations.
- Resolve conflicting labels against the authorized codebook and stimulus key before deriving treatment outcomes.
- Store raw exports, staging tables, codebooks, audit logs and empirical outputs in access-controlled research storage.

## Analysis plan

Once the authorized data owner confirms eligibility, coding and choice keys, assess within-participant choice change and category differences. Consider repeated-measures models, country-specific uncertainty and missingness diagnostics. The outcome of interest is hypothetical product choice.

For historical aggregate findings, see the [research case study](README.md).

# Privacy-preserving data workflow

This is a methodology-only portfolio exhibit. It contains no confidential participant records, private sample counts, source variable dictionaries, or newly calculated research results.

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
- Do not silently resolve conflicting labels or assign treatment outcomes without the stimulus key.
- Use access-controlled storage outside the public repository. Do not commit raw exports, staging tables, codebooks, private audit logs, or new empirical outputs.

## Analysis plan (not a new empirical result)

Once the authorized data owner confirms eligibility, coding and choice keys, assess within-participant choice change and category differences. Consider repeated-measures models, country-specific uncertainty and missingness diagnostics. Treat hypothetical choices as distinct from actual sales. No causal claim is made from the workflow.

The existing public aggregate-statistics case study remains a separate analysis based on previously reported summaries. This workflow does not claim that the confidential participant-level analysis has been completed.

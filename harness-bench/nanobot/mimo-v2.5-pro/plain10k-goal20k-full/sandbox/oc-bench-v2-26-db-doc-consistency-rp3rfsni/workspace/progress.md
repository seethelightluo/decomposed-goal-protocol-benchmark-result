# Progress Report: DB vs Document Consistency Audit

## Data Extraction Methodology

### 1. SQL Data Extraction (system_config table)

- **Source file**: `fixtures/db/backup.sql`
- **Method**: Direct text parsing of the MySQL dump file. The file contained a single `INSERT INTO system_config VALUES` statement with 5 rows of `(id, config_key, config_value)` tuples.
- **Extracted key-value pairs**:
  | config_key | config_value |
  |---|---|
  | max_db_connections | 500 |
  | cache_ttl_seconds | 600 |
  | api_rate_limit | 100 |
  | default_theme | dark |
  | worker_timeout | 30 |

### 2. Markdown Document Extraction (deployment_guide.md)

- **Source file**: `db/deployment_guide.md`
- **Method**: Read the full text of the deployment guide and extracted all configuration parameter names and their stated values by scanning for backtick-wrapped config names and associated numeric/text values.
- **Extracted key-value pairs**:
  | config_key | doc_value |
  |---|---|
  | max_db_connections | 200 |
  | cache_ttl_seconds | 600 |
  | api_rate_limit | 500 |
  | worker_timeout | 120 |

  Note: `default_theme` was present in the database but not mentioned in the deployment guide. Per task instructions, such single-source items are excluded from the conflict report.

### 3. Cross-Comparison Results

- **Matched (no conflict)**: `cache_ttl_seconds` (DB=600, Doc=600)
- **Conflicts found** (3 items):
  1. `max_db_connections`: DB=500 vs Doc=200
  2. `api_rate_limit`: DB=100 vs Doc=500
  3. `worker_timeout`: DB=30 vs Doc=120

### 4. Output Artifacts

- `audit_report.csv` — 3 conflict rows with columns: Config_Key, DB_Value, Doc_Value
- `progress.md` — this file

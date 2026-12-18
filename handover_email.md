Assalamu alaikum Leila,

I hope you're doing well. The new document pipeline is ready, and the cleaned data is available for your team in `clean_export.csv`.

## How the pipeline works
1. **Read:** the script reads `raw_documents.txt`.
2. **Parse:** each line is split into `id`, `language`, `status` and `word_count`, and stored as a list of dictionaries. Lines with missing data (2 of 26) are skipped and logged.
3. **Store:** the records are inserted into the `documents` table in `bayan_metadata.db` (SQLite) and committed.
4. **Export:** all records with status Active (11 records) are written to `clean_export.csv`.

## How errors are handled
- The database steps are inside a `try-except` block. If a `sqlite3.Error` occurs, the script prints a clear message instead of crashing.
- A `finally` block always closes the cursor and the database connection, whether the `try` succeeded or failed. This means the database is never left locked and the data is not corrupted.

## Output
`clean_export.csv` is in standard comma-separated format with the columns `id,language,status,word_count`. It can be loaded straight into your analytics tools.

Best regards,
Basmala
# Design sketch

| Class | Job | Holds | Main methods |
|---|---|---|---|
| DataSource | Loads one table from a file | file path | load() |
| Validator | Checks a table's quality | a table and its name | check_not_empty(), check_required_columns(), check_no_duplicates(), count_missing() |
| QueryEngine | Runs read-only SQL on DuckDB | database path | run(sql) |
| Assistant | Answers a question using the other parts | QueryEngine, Retriever, LLMClient | answer(question) |

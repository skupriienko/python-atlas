# Specification: `python-atlas`

## Purpose
Provide a categorized, semicolon-delimited catalog (`Awesome_Python_Learning.csv`) and browsable Markdown index (`README.md`) of 1,520 Python learning, interview, and software engineering resources.

## Dataset Schema (`Awesome_Python_Learning.csv`)
- Delimiter: `;` (UTF-8)
- Columns: `Title`, `URL`, `Category`

## Invariants
1. All rows conform to the 3-column semicolon-delimited schema.
2. Offline tests and examples validate the catalog without network access.

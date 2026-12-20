# Preparing Markdown documents for AI retrieval

Prepare documents for an AI retrieval pipeline before chunking and embedding them.

Turn a document tree into UTF-8 Markdown for indexing. Keeping original extensions prevents report.pdf and report.docx from mapping to the same file. Existing files are skipped and the process returns a nonzero status if any conversion fails.

~~~sh
python -m pip install -r requirements.txt
python convert.py sample output
python -m unittest
~~~

Inspect output/brief.html.md for the heading and release note. Run the command again to exercise overwrite protection. Use trusted local files and an output folder outside the input directory. Tests use a stub converter so they can run without model downloads or document parsers.

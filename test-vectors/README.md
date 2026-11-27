# Test Vectors

Small code samples with reference findings, used to compare models and prompts for the AI rules.

| Test ID | Rule | Expected | What is tested |
|---------|------|----------|----------------|
| DOC006-01 | DOC006 | fail | Docstring documents a parameter that does not exist |
| DOC006-02 | DOC006 | pass | Correct docstrings, including short one-liners |
| DOC006-03 | DOC006 | fail | Docstring gets the default value and the sort order wrong |

The expected findings for each test are in `expected.yaml`.

## Running

With both repositories cloned in the same folder:

```
coding-best-practices-for-oss-action/
eoepca-appquality-test-files/
```

Install the tool and set the AI model connection:

```bash
cd coding-best-practices-for-oss-action
python3.11 -m venv venv   # needs Python 3.11 or newer
. venv/bin/activate
pip install -e .

export AI_MODEL_PROVIDER=...
export AI_MODEL_BASE_URL=...
export AI_MODEL_API_KEY=...
export AI_MODEL_NAME=...
```

Run a test:

```bash
python -m coding_best_practices_for_oss --rules DOC006 \
    --path-to-check ../eoepca-appquality-test-files/test-vectors/DOC006-01
```

Compare the output with `expected.yaml` and note the results in a copy of `results-template.xlsx`.

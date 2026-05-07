# GenAI Databricks Integration

A comprehensive platform integrating real OpenAI GenAI model calls with Databricks analytics.

## Features

- Natural language to SQL conversion using OpenAI
- AI-powered insights on Databricks query results
- AI-generated ML pipeline design
- Databricks connector mock for easy extension

## Requirements

- Python 3.10+
- `openai` Python package
- `OPENAI_API_KEY` environment variable

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Set your OpenAI API key:

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your_openai_api_key"
```

Mac/Linux:

```bash
export OPENAI_API_KEY="your_openai_api_key"
```

3. Update the Databricks workspace URL in `src/integration.py` if needed.

4. Run the integration:

```bash
python src/integration.py
```

## Notes

- The current Databricks connector is a mock implementation. Replace `DatabricksConnector.run_query` with actual Databricks SDK or REST API logic for production use.
- The OpenAI model is used for SQL translation, AI insights, and pipeline generation.

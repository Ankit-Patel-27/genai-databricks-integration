# GenAI Databricks Integration
# Combining AI capabilities with Databricks analytics

import json
import os
import time
from datetime import datetime

import openai

class GenAIDatabricksIntegration:
    def __init__(self, databricks_url, ai_api_key=None, model="gpt-4o-mini"):
        self.databricks_url = databricks_url
        self.ai_api_key = ai_api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        self.sessions = []
        self._configure_openai()

    def _configure_openai(self):
        if not self.ai_api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY or pass ai_api_key.")
        openai.api_key = self.ai_api_key

    def _call_openai(self, prompt, temperature=0.2, max_tokens=400):
        response = openai.ChatCompletion.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant that converts natural language into SQL and generates AI insights for Databricks data."},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return response.choices[0].message["content"].strip()

    def create_ai_session(self, session_name):
        session = {
            "id": f"session_{len(self.sessions)}",
            "name": session_name,
            "created_at": datetime.now().isoformat(),
            "queries": []
        }
        self.sessions.append(session)
        return session

    def natural_language_to_sql(self, nl_query):
        prompt = f"Translate the following natural language request into a SQL query for a Databricks Delta table environment. Return only the SQL query.\n\nRequest: {nl_query}"
        sql = self._call_openai(prompt)
        if "select" not in sql.lower():
            # fallback if the model returns wrapped text
            sql = sql.split("\n")[-1].strip()
        return sql

    def generate_ai_insights(self, sql, data_preview):
        prompt = (
            "Analyze the following SQL query and sample results from a Databricks Delta table, and return a JSON object with summary, anomalies, "
            "and recommendations. Do not include any extra explanation.\n\n"
            f"SQL:\n{sql}\n\n"
            f"Sample results:\n{json.dumps(data_preview, indent=2)}"
        )
        response = self._call_openai(prompt, temperature=0.3)
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            return {"insights": response}

    def execute_ai_enhanced_query(self, nl_query):
        sql = self.natural_language_to_sql(nl_query)
        print(f"Converted '{nl_query}' to SQL: {sql}")

        databricks = DatabricksConnector(self.databricks_url)
        result = databricks.run_query(sql)

        insights = self.generate_ai_insights(sql, result.get("data", []))
        return {
            "query": sql,
            "result": result,
            "ai_insights": insights
        }

    def generate_ml_pipeline(self, data_description):
        prompt = (
            "Generate a JSON object describing a Databricks ML pipeline for the following dataset description. "
            "Include data ingestion, preprocessing, feature engineering, training, and deployment steps.\n\n"
            f"Description: {data_description}"
        )
        response = self._call_openai(prompt, temperature=0.4)
        try:
            pipeline = json.loads(response)
        except json.JSONDecodeError:
            pipeline = {
                "description": data_description,
                "steps": [
                    {"type": "data_ingestion", "source": "databricks_delta"},
                    {"type": "data_preprocessing", "method": "ai_cleaning"},
                    {"type": "feature_engineering", "ai_generated": True},
                    {"type": "model_training", "algorithm": "auto_ml"},
                    {"type": "model_deployment", "target": "databricks_serving"}
                ]
            }
        return pipeline

class DatabricksConnector:
    def __init__(self, workspace_url):
        self.workspace_url = workspace_url

    def connect(self):
        print("Connected to Databricks workspace")
        return True

    def run_query(self, sql):
        print(f"Executing on Databricks: {sql}")
        # In a real implementation, connect to Databricks SQL endpoint or use the SDK
        return {"status": "success", "data": [{"id": 1, "value": 42}, {"id": 2, "value": 87}]}

# Example usage
if __name__ == "__main__":
    integration = GenAIDatabricksIntegration(
        databricks_url="https://workspace.databricks.com",
        ai_api_key=os.getenv("OPENAI_API_KEY")
    )

    session = integration.create_ai_session("Data Analysis Session")
    print(f"Created session: {session['name']}")

    queries = [
        "show me all users",
        "count total sales",
        "average price"
    ]

    for query in queries:
        result = integration.execute_ai_enhanced_query(query)
        print("Result:", json.dumps(result, indent=2))
        print("---")

    pipeline = integration.generate_ml_pipeline("Customer transaction data")
    print("Generated ML Pipeline:", json.dumps(pipeline, indent=2))
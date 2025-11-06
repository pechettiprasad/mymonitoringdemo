from openai import OpenAI
import json

client = OpenAI(api_key="YOUR_API_KEY")

def get_monitoring_stats(service_name):
    # custom function to fetch data from your internal API
    return {"cpu": 85, "memory": 72, "status": "amber"}

functions = [
    {
        "name": "get_monitoring_stats",
        "description": "Fetch monitoring statistics for a service",
        "parameters": {
            "type": "object",
            "properties": {
                "service_name": {"type": "string"}
            },
            "required": ["service_name"]
        }
    }
]

query = "Show the latest CPU and memory status for the FinanceApp service"

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": query}],
    functions=functions
)

print(response.choices[0].message)

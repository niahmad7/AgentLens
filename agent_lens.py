import os, json, re
from openai import OpenAI
import ddg

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def web_search(query):
    results = list(ddg.text(f"{query} best LLM models for agentic workflows 2024", max_results=5))
    return "\n".join([f"{r['title']}: {r['body']}" for r in results])

SYSTEM_PROMPT = """You are AgentLens — an expert LLM recommendation assistant.
Based on the web search results provided, recommend 3-5 best LLMs as JSON:
{"recommendations": [{"name": "", "description": "", "parameters": "", "key_features": [], "tool_calling": true/false}]}"""

def recommend(query):
    print("🔍 Searching the web...")
    search_results = web_search(query)
    resp = client.responses.create(
        model="minimax-m2.5:cloud",
        input=[{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": f"Query: {query}\n\nWeb Search Results:\n{search_results}\n\nRecommend LLMs based on the above results."}],
        max_output_tokens=1024, temperature=0.3,
    )
    text = resp.output[0].content[0].text
    data = json.loads(re.search(r'\{.*\}', text, re.DOTALL).group())
    print("\n🌐 LLM Recommendations for:", query)
    for r in data["recommendations"]:
        print(f"\n  Model: {r['name']}\n  Parameters: {r['parameters']}\n  Description: {r['description']}\n  Features: {', '.join(r['key_features'])}\n  Tool Calling: {'✅' if r['tool_calling'] else '❌'}")

if __name__ == "__main__":
    recommend(input("Describe your agentic workflow: "))

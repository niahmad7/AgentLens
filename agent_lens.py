import json, re, shutil, textwrap
from openai import OpenAI

# Handle renamed duckduckgo package
try:
    from ddgs import DDGS
except ImportError:
    from duckduckgo_search import DDGS  # fallback for older installs

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def search_web(query):
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=7))
        return "\n".join(f"- {r['title']}: {r['body']}" for r in results)

def recommend_models(user_query):
    web = search_web(f"best LLMs for agentic workflows {user_query} function calling 2026")
    prompt = f"""You are an LLM expert for agentic AI (tool use, function calling).
Based on web search below, return ONLY a JSON list of recommended models (5-7 models).
Each: {{"model_name":"","description":"","parameters":"","key_features":"","tool_function_calling_support":""}}
Web: {web}
User: {user_query}
JSON:"""
    resp = client.chat.completions.create(
        model="minimax-m2.5:cloud",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    text = resp.choices[0].message.content.strip()
    match = re.search(r"\[.*\]", text, re.DOTALL)
    return json.loads(match.group()) if match else []

def display_table(models):
    if not models:
        print("No models found.")
        return
    term_width = shutil.get_terminal_size((100, 24)).columns
    # Column headers and their proportional weights (sum to 1.0)
    headers = ["Model", "Description", "Params", "Features", "Tool Call"]
    weights = [0.20, 0.30, 0.10, 0.25, 0.15]  # match header order
    # Calculate width for each column
    available = term_width - (len(headers) * 3 + 1)  # borders and separators
    widths = [max(10, int(available * w)) for w in weights]
    # Create separator line
    sep = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    # Print header
    print(sep)
    header_line = "| " + " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers)) + " |"
    print(header_line)
    print(sep)
    # Print each model
    for m in models:
        # Prepare row data in same order as headers
        row = [
            m.get('model_name', 'N/A'),
            m.get('description', 'N/A'),
            m.get('parameters', 'N/A'),
            m.get('key_features', 'N/A'),
            m.get('tool_function_calling_support', 'N/A')
        ]
        # Wrap each cell to its column width
        wrapped_rows = [textwrap.wrap(str(cell), width=widths[i]) for i, cell in enumerate(row)]
        max_lines = max(len(wr) for wr in wrapped_rows) if wrapped_rows else 1
        # Print each line of the row
        for line_idx in range(max_lines):
            line_cells = []
            for col_idx, wrapped in enumerate(wrapped_rows):
                if line_idx < len(wrapped):
                    line_cells.append(wrapped[line_idx].ljust(widths[col_idx]))
                else:
                    line_cells.append(" " * widths[col_idx])
            print("| " + " | ".join(line_cells) + " |")
        print(sep)
    print(f"✅ Total models: {len(models)}")

def main():
    print("AgentLens – LLM Recommender for Agentic Workflows (Ollama + DDG)")
    query = input("Describe your agentic workflow: ").strip()
    if not query:
        query = "marketing agentic flow with tool use"
    print("\n🔍 Searching web & generating recommendations...")
    recs = recommend_models(query)
    display_table(recs)

if __name__ == "__main__":
    main()
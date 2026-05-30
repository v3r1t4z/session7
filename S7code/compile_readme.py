import os

def read_log(filename):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return f.read().strip()
    return "Log file not found."

readme_content = """# EAG V3 - Session 7 RAG Implementation

This repository contains the completed Session 7 RAG agent. The agent architecture successfully implements vector-based memory retrieval and new MCP tools (`index_document`, `search_knowledge`) while rigorously maintaining role boundaries (no tool names inside Perception).

## 1. Corpus Manifest

The corpus is a Personal Digital Garden containing 55 unique journal entries.
"""

manifest_path = "sandbox/corpus/manifest.txt"
if os.path.exists(manifest_path):
    with open(manifest_path, "r") as f:
        manifest_files = f.read().splitlines()
        readme_content += f"\n**Total Files Indexed:** {len(manifest_files)}\n\n"
        for idx, file in enumerate(manifest_files[:10]):
            readme_content += f"- `{file}`\n"
        if len(manifest_files) > 10:
            readme_content += f"- ... and {len(manifest_files) - 10} more files.\n"
else:
    readme_content += "\nManifest not found.\n"

readme_content += "\n## 2. Eight Base Queries (A through H)\n\n"

base_queries = {
    "A": ("Shannon Wikipedia", "../query_a.log"),
    "B": ("Tokyo activities and weather", "../query_b.log"),
    "C1": ("Mom's birthday (Run 1)", "../query_c1.log"),
    "C2": ("Mom's birthday (Run 2)", "../query_c2.log"),
    "D": ("Asyncio research", "../query_d.log"),
    "E": ("Single-document index and extract", "../query_e.log"),
    "F1": ("Cross-run document recall (Run 1)", "../query_f1.log"),
    "F2": ("Cross-run document recall (Run 2)", "../query_f2.log"),
    "G": ("Synonym recall", "../query_g.log"),
    "H": ("Cross-document synthesis", "../query_h.log"),
}

for q_id, (title, log_file) in base_queries.items():
    readme_content += f"### Query {q_id}. {title}\n"
    readme_content += "```text\n"
    readme_content += read_log(log_file)
    readme_content += "\n```\n\n"

readme_content += "## 3. Five Custom Queries (With and Without Index)\n\n"

custom_queries = [
    ("Q1 (Keyword): Favorite chess opening", "../query_custom_1_fail.log", "../query_custom_1_success.log"),
    ("Q2 (Keyword): Tech stack for rapid prototyping", "../query_custom_2_fail.log", "../query_custom_2_success.log"),
    ("Q3 (Keyword): Quick nutritious meal", "../query_custom_3_fail.log", "../query_custom_3_success.log"),
    ("Q4 (Semantic): Upcoming vacation with buddies", "../query_custom_4_fail.log", "../query_custom_4_success.log"),
    ("Q5 (Semantic): Recent milestone in aquatic lessons", "../query_custom_5_fail.log", "../query_custom_5_success.log"),
]

for title, fail_log, success_log in custom_queries:
    readme_content += f"### {title}\n\n"
    readme_content += "**Without Index (Failure):**\n"
    readme_content += "```text\n"
    readme_content += read_log(fail_log)
    readme_content += "\n```\n\n"
    readme_content += "**With Index (Success):**\n"
    readme_content += "```text\n"
    readme_content += read_log(success_log)
    readme_content += "\n```\n\n"

with open("../README.md", "w") as f:
    f.write(readme_content)

print("README.md successfully generated.")

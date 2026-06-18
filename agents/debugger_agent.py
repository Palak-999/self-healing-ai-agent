from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")

def fix_code(error_log, code):

    prompt = f"""
You are a Python debugging expert.

Error Log:
{error_log}

Code:
{code}

Fix the bug.

Return ONLY the corrected Python code.
"""

    response = llm.invoke(prompt)

    return response.content
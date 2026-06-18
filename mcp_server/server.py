from fastmcp import FastMCP
import subprocess

mcp = FastMCP("CodeFixTools")

@mcp.tool()
def read_file(path: str):
    with open(path, "r") as f:
        return f.read()

@mcp.tool()
def write_file(path: str, content: str):
    with open(path, "w") as f:
        f.write(content)
    return "File updated"

@mcp.tool()
def run_tests():
    result = subprocess.run(
        ["pytest"],
        capture_output=True,
        text=True
    )
    return result.stdout

if __name__ == "__main__":
    mcp.run()
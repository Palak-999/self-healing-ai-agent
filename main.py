from scheduler.watcher import check_logs
from agents.debugger_agent import fix_code

# Read logs
error = check_logs()

# Read source code
with open("src/calculator.py", "r") as f:
    code = f.read()

# Generate fix
fixed_code = fix_code(error, code)

print("\n===== AI RESPONSE =====\n")
print(fixed_code)

# Save fixed code
with open("src/calculator.py", "w") as f:
    f.write(fixed_code)

print("\nCode updated successfully!")
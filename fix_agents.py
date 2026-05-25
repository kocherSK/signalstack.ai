import os
import shutil

# Replace rca_agent.py
if os.path.exists("app/agents/rca_agent.py"):
    os.remove("app/agents/rca_agent.py")
shutil.move("app/agents/rca_agent_fixed.py", "app/agents/rca_agent.py")

# Replace consolidated_agent.py
if os.path.exists("app/agents/consolidated_agent.py"):
    os.remove("app/agents/consolidated_agent.py")
shutil.move("app/agents/consolidated_agent_fixed.py", "app/agents/consolidated_agent.py")

print("✅ Both files replaced successfully!")
print("- rca_agent.py fixed (corrected objectives numbering and closing quotes)")
print("- consolidated_agent.py fixed (added objective 3 for grouping)")

import time
from agents import Runner
from agent.info import info_agent

start = time.time()
result = Runner.run_sync(info_agent, "What was our total revenue last month?")
print(result.final_output)
print(f"Took {time.time() - start:.1f} seconds")
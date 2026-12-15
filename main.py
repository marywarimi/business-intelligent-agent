from agents import Runner
from agent.info import info_agent

result = Runner.run_sync(info_agent, "Hi Info! Who are you and what can you help me with?")
print(result.final_output)
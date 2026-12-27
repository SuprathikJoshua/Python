# Creation of Tuples 
agents = ("claude", "codex", "gemini")

# Extraction of Tuples 
(agent1, agent2, agent3) = agents

print(f"Main agents are : {agent1}, {agent2}, {agent3}")

# Tuples are used in the background by Python
age, amount = 19, 20000

# Membership testing - case sensitive
print(f"Agent present ? : {'claude' in agents}") # True
print(f"Agent present ? : {'Claude' in agents}") # False
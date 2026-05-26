from google.adk.agents import Agent

root_agent = Agent(
    name="study_helper",
    model="gemini-2.0-flash",
    instruction="You are a helpful study assistant."
)

print("Agent created successfully!")

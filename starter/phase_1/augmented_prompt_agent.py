from workflow_agents.base_agents import AugmentedPromptAgent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Retrieve OpenAI API key from environment variables
openai_api_key = os.getenv("OPENAI_API_KEY")

prompt = "What is the capital of France?"
persona = "You are a college professor; your answers always start with: 'Dear students,'"

augmented_agent = AugmentedPromptAgent(openai_api_key, persona)

augmented_agent_response = augmented_agent.respond(prompt)

# Print the agent's response
print(augmented_agent_response)

# The agent most likely relied on the general world knowledge stored in the gpt-4.1-mini model
# to know that Paris is the capital of France.
# The persona in the system prompt changed the style of the answer rather than its facts: the reply
# opens with "Dear students," and reads like a professor addressing a class, instead of a bare answer.

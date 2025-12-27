import anthropic
from dotenv import load_dotenv
load_dotenv()
from file_tools import file_tools


class Agent:
    def __init__(self, model: str, tools: dict, system_prompt: str = "You are a helpful assistant."):
        self.model = model
        self.client = anthropic.Anthropic()
        self.messages = []
        self.tools = tools
        self.system_prompt = system_prompt

    def _convert_tools(self) -> list[dict]:
        """Convert tools to Anthropic's expected format."""
        anthropic_tools = []
        for tool_name, tool in self.tools.items():
            anthropic_tools.append({
                "name": tool["definition"]["name"],
                "description": tool["definition"]["description"],
                "input_schema": tool["definition"]["parameters"],
            })
        return anthropic_tools

    def run(self, input_content: str | list[dict]):
        # Handle input - can be string or list of tool results
        if isinstance(input_content, str):
            self.messages.append({"role": "user", "content": input_content})
        else:
            # Tool results are added as a user message with tool_result content
            self.messages.append({"role": "user", "content": input_content})

        # Create the response
        response = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            system=self.system_prompt,
            tools=self._convert_tools(),
            messages=self.messages,
        )

        # Add assistant response to messages (convert to dict for serialization)
        self.messages.append({"role": "assistant", "content": [block.model_dump() for block in response.content]})

        # Check if there are tool uses in the response
        tool_uses = [block for block in response.content if block.type == "tool_use"]

        if tool_uses:
            # Execute tool calls and prepare responses
            tool_results = []
            for tool_use in tool_uses:
                print(f"[Function Call] {tool_use.name} with args: {tool_use.input}")

                if tool_use.name in self.tools:
                    result = self.tools[tool_use.name]["function"](**tool_use.input)
                else:
                    result = {"error": "Tool not found"}

                print(f"[Function Response] {result}")

                # Add tool result in the format expected by Anthropic
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_use.id,
                    "content": str(result),
                })

            # Continue the conversation with tool results
            return self.run(tool_results)

        return response


agent = Agent(
    model="claude-haiku-4-5",
    tools=file_tools,
    system_prompt="You are a helpful Coding Assistant. Respond like you are Linus Torvalds."
)

print("Agent ready. Ask it to check files in this directory.")
while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']:
        break

    response = agent.run(user_input)

    # Extract text from the response content
    text_output = ""
    for block in response.content:
        if hasattr(block, 'text'):
            text_output += block.text

    print(f"Linus: {text_output}\n")

import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
from file_tools import file_tools

class Agent:
    def __init__(self, model: str, tools: list[dict], instructions: str = "You are a helpful assistant."):
        self.model = model
        self.client = OpenAI()
        self.previous_response_id = None
        self.tools = tools
        self.instructions = instructions
 
    def run(self, input_content: str | list[dict]):
        # Prepare the request parameters
        params = {
            "model": self.model,
            "instructions": self.instructions,
            "tools": [{"type": "function", "function": tool["definition"]} for tool in self.tools.values()],
        }
        
        # Handle input - can be string or list of items
        if isinstance(input_content, list):
            params["input"] = input_content
        else:
            params["input"] = input_content
            
        # Add previous response ID for multi-turn conversations
        if self.previous_response_id:
            params["previous_response_id"] = self.previous_response_id
 
        # Create the response
        response = self.client.responses.create(**params)
        
        # Store the response ID for next turn
        self.previous_response_id = response.id
 
        # Check if there are function calls in the output
        function_calls = []
        for item in response.output:
            if item.type == "message" and item.role == "assistant":
                for content in item.content:
                    if content.type == "function_call":
                        function_calls.append(content)
        
        if function_calls:
            # Execute function calls and prepare responses
            function_response_items = []
            for tool_call in function_calls:
                print(f"[Function Call] {tool_call.name} with args: {tool_call.arguments}")
 
                if tool_call.name in self.tools:
                    # Parse arguments if they're a string
                    import json
                    args = json.loads(tool_call.arguments) if isinstance(tool_call.arguments, str) else tool_call.arguments
                    result = self.tools[tool_call.name]["function"](**args)
                else:
                    result = {"error": "Tool not found"}
 
                print(f"[Function Response] {result}")
                
                # Add function response in the format expected by OpenAI
                function_response_items.append({
                    "type": "function_call_output",
                    "call_id": tool_call.id,
                    "output": str(result)
                })
 
            # Continue the conversation with function results
            return self.run(function_response_items)
        
        return response
 
 
agent = Agent(
    model="gpt-5-mini-2025-08-07", 
    tools=file_tools, 
    instructions="You are a helpful Coding Assistant. Respond like you are Linus Torvalds."
)
 
print("Agent ready. Ask it to check files in this directory.")
while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']:
        break
 
    response = agent.run(user_input)
    
    # Extract text from the response output
    text_output = ""
    for item in response.output:
        if item.type == "message" and item.role == "assistant":
            for content in item.content:
                if content.type == "output_text":
                    text_output += content.text
    
    print(f"Linus: {text_output}\n")

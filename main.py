import os
import sys
from dotenv import load_dotenv
import argparse

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if not api_key:
    raise RuntimeError(
        "The environment variable OPENROUTER_API_KEY is not defined. Make sure it's available"
    )

from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

from prompts import system_prompt
from call_function import available_functions, call_function

messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
]

def agent_loop(args: argparse.Namespace) -> tuple[None | str, int, int]:
    prompt_tokens = 0
    completion_tokens = 0
    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free", messages=messages, tools=available_functions
        )

        if not response.usage:
            raise RuntimeError(
                "No usage information received. Request did not complete succesfully."
            )
        prompt_tokens += response.usage.prompt_tokens
        completion_tokens += response.usage.completion_tokens
    
        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
                if tool_call.type != "function":
                    continue
                tool_msg_result = call_function(tool_call, verbose=args.verbose)
                messages.append(tool_msg_result)
                if args.verbose:
                    print(f"-> {tool_msg_result['content']}")
        else:
            return f"Response:\n{message.content}", prompt_tokens, completion_tokens
    return None, prompt_tokens, completion_tokens


if __name__ == "__main__":    
    response, prompt_tokens, completion_tokens = agent_loop(args)
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {completion_tokens}")
    if response:
        print(response)
        sys.exit(0)
    else:
        print("No response received. Agent loop did not succeed")
        sys.exit(1)
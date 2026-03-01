import os
from dotenv import load_dotenv
import sys
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai

if api_key is None:
    raise RuntimeError("GEMINI_API_KEY not found. Create a .env file with GEMINI_API_KEY='...'.")

import argparse
from prompts import system_prompt
from call_function import *

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

from google.genai import types

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

def main():
    iterations = 0
    for _ in range(20):
        iterations += 1
        client = genai.Client(api_key=api_key)
        
        response = client.models.generate_content(
            model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
        )

        for candidate in response.candidates:
            messages.append(candidate.content)

        token_prompt = response.usage_metadata.prompt_token_count
        token_candidate = response.usage_metadata.candidates_token_count
        function_results = []

        if token_prompt == None or token_candidate == None:
            raise RuntimeError
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {token_prompt}")
            print(f"Response tokens: {token_candidate}")
        if not response.function_calls:
            print(response.text)
            return
        else:
            for func in response.function_calls:
                print(func.name)
                function_call_result = call_function(func, args.verbose)
                
                if len(function_call_result.parts) == 0:
                    raise Exception("Error: empty .parts")
                if function_call_result.parts[0].function_response == None:
                    raise TypeError ("Error: is none")
                if function_call_result.parts[0].function_response.response == None:
                    raise TypeError("Error: is none")
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

        messages.append(types.Content(role="user", parts=function_results))
    if iterations == 20:
        sys.exit(1)
if __name__ == "__main__":
    main()

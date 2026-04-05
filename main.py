import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import *

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError('GEMINI_API_KEY not found!')

client = genai.Client(api_key=api_key)

def generate_content(client, messages):

    response = client.models.generate_content(
        model = "gemini-2.5-flash",
        contents = messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0.2),
        )
    
    if response.usage_metadata is None:
        raise RuntimeError("Failed API Request")
    
    return response


def main():

    conversation_history = []
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):

        response = generate_content(client, messages)

        if response.candidates != None and len(response.candidates) >= 0:

            for candidate in response.candidates:
                messages.append(candidate)

        function_results = []

        if response.function_calls != None:
            for function_call in response.function_calls:
                print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = call_function(function_call)

                if function_call_result.parts == []:
                    raise Exception("Empty parts list")
                
                if function_call_result.parts[0].function_response == []:
                    raise Exception("First item response in parts list is empty")
                
                if function_call_result.parts[0].function_response.response == []:
                    raise Exception("No function result")
                
                function_results.append(function_call_result.parts[0])

                #print(f"-> {function_call_result.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_results))

        else:

            if args.verbose == True:
        
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
                #print(f"-> {function_call_result.parts[0].function_response.response}")

            print(f"Response:\n{response.text}")
            sys.exit(0)
    
    print("Maximum number of iterations reached!")
    sys.exit(1)


if __name__ == "__main__":
    main()

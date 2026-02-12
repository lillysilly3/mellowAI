import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not found in .env file")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0),
    )

    if response.usage_metadata is None:
        raise RuntimeError("API request failed: usage_metadata is None")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    functions = response.function_calls
    if functions:
        function_results = []
        
        for function in functions:
            #print(f"Calling function: {function.name}({function.args})")
            function_call_result = call_function(function, verbose=args.verbose)
            # is list empty before using it
            if not function_call_result.parts:
                raise Exception("Error: No parts found in function_call_result")
        
            first_item = function_call_result.parts[0]
            if first_item.function_response is None:
                raise Exception("Error: function_respomse is None in first_item")
                
            if first_item.function_response.response is None:
                raise Exception("Error: respomse is None in function_response")
            
            function_results.append(function_call_result.parts[0])

            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            
    else:
        print(response.text)
        

if __name__ == "__main__":
    main()

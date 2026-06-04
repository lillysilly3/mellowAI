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

    for _ in range(20):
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

        # Add all candidates to the conversation history
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
                
        functions = response.function_calls
        
        if functions:
            # Initialize list to store function results
            function_results = []
            
            for function in functions:
                # Call the function
                function_call_result = call_function(function, verbose=args.verbose)
                
                # Check if list is empty before using it
                if not function_call_result.parts:
                    raise Exception("Error: No parts found in function_call_result")
            
                first_item = function_call_result.parts[0]
                
                if first_item.function_response is None:
                    raise Exception("Error: function_response is None in first_item")
                    
                if first_item.function_response.response is None:
                    raise Exception("Error: response is None in function_response")
                
                function_results.append(function_call_result.parts[0])
                
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

                messages.append(types.Content(role="tool", parts=function_results))
                
        else:
            print(response.text)
            return
    print("Error: Maximum iterations reached without a final response from the model.")
    exit(1)


if __name__ == "__main__":
    main()

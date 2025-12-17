from json_helpers import extract_json
from openai_module import generate_text_with_conversation
from prompts import react_system_prompt
from sample_functions import get_weather
city = "PLANO"

available_actions = {
    "get_weather": get_weather
    }
prompt = f"""
How is the Digital marketing in {city} ?"""

messages=[
    {"role": "system", "content": react_system_prompt},
    {"role": "user", "content": prompt}
]

turn_count = 1
max_turns = 5

while turn_count <= max_turns:
    print(f"Loop: {turn_count}")
    turn_count += 1

    response = generate_text_with_conversation(messages, model="gpt-5-nano")
    print(f"Response: {response}")
    json_function = extract_json(response)

    if json_function:
            function_name = json_function[0]['function_name']
            function_params = json_function[0]['function_params']
            if function_name not in available_actions:
                raise Exception(f"Unknown action: {function_name}: {function_params}")
            print(f" -- running {function_name} {function_params}")
            action_function = available_actions[function_name]
            #call the function
            result = action_function(**function_params)
            function_result_message = f"Action_Response: {result}"
            messages.append({"role": "user", "content": function_result_message})
            print(function_result_message)
    else:
         break
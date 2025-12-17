from openai_module import generate_text_basic
from prompts import react_system_prompt
city = "dallas"

prompt = f"""
should I take an umbrella today in {city} ?"""

response = generate_text_basic(prompt, model="gpt-5-nano", system_prompt=react_system_prompt)
print(response)
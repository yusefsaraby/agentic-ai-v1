from openai_module import generate_text_basic
from sample_functions import get_weather
city = "dallas"
current_weather = get_weather(city);
prompt = f"should I take an umbrella today in {city} if the weather is {current_weather}?"
response = generate_text_basic(prompt)
print(response)
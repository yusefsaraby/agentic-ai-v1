from openai_module import generate_text_basic   
prompt = "should I take an umbrella today in 75082?"
response = generate_text_basic(prompt)
print(response)
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load env variables
load_dotenv()

#Create instance of the OpenAI class
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_text_basic(prompt: str, 
                        model = "gpt-5-nano", 
                        system_prompt : str = "should I take an umbrella today in California?") -> str:
   
    print(f"Using model: {model}")

    response = openai_client.chat.completions.create(model=model,
                                              messages=[
                                                  {"role": "system", "content": system_prompt},
                                                  {"role": "user", "content": prompt}
                                              ])
    return response.choices[0].message.content


def generate_text_with_conversation(messages, model = "gpt-5-nano"):
    response = openai_client.chat.completions.create(model=model,
                                              messages=messages)
    return response.choices[0].message.content
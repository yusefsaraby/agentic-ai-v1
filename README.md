# Agentic AI v1 - ReAct Pattern Tutorial

A tutorial implementation of an AI agent using the ReAct (Reasoning and Acting) pattern with OpenAI's API. This project demonstrates how to build an intelligent agent that can reason about questions and execute functions to gather information before providing answers.

## Overview

This project implements a weather-checking agent that uses the ReAct pattern to:
- Understand user questions about weather
- Determine when it needs to call functions to get information
- Execute those functions and use the results to answer questions
- Loop through multiple reasoning and action steps until it has enough information

## Project Structure

```
.
├── openai_module.py              # OpenAI API wrapper functions
├── prompts.py                    # ReAct system prompt template
├── sample_functions.py           # Available functions (weather lookup)
├── json_helpers.py               # JSON extraction and validation utilities
├── ra_with_functions_test.py    # Main ReAct agent with function calling
├── ra_test.py                    # Simple ReAct agent test
├── hc_agent.py                   # Hardcoded agent example
├── test.py                       # Basic OpenAI test
└── .env                          # Environment variables (not in git)
```

## Prerequisites

- Python 3.8+
- OpenAI API key

## Setup

1. **Clone or navigate to the project directory**
   ```bash
   cd /home/ysaraby/projects/tutorial/agentic-ai-v1
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv myenv
   source myenv/bin/activate  # On Linux/Mac
   # myenv\Scripts\activate   # On Windows
   ```

3. **Install required packages**
   ```bash
   pip install openai python-dotenv pydantic
   ```

4. **Set up your environment variables**

   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## How to Run

### 1. Basic Test
Tests basic OpenAI API connectivity:
```bash
python test.py
```

### 2. Hardcoded Agent
Simple agent with hardcoded weather function call:
```bash
python hc_agent.py
```

### 3. ReAct Agent (Simple)
Agent using the ReAct prompt pattern:
```bash
python ra_test.py
```

### 4. ReAct Agent with Function Calling (Main Implementation)
Full implementation with automatic function calling:
```bash
python ra_with_functions_test.py
```

This is the most advanced example that:
- Parses the user's question
- Determines which function to call
- Extracts function calls from the model's response as JSON
- Executes the function
- Passes results back to the model
- Continues the loop until the final answer is ready

## How It Works

### The ReAct Pattern

The ReAct pattern works in a loop:

1. **Thought**: The agent reasons about what information it needs
2. **Action**: The agent decides which function to call and with what parameters
3. **PAUSE**: The agent waits for the function result
4. **Action_Response**: The function result is provided back to the agent
5. **Answer**: Once the agent has enough information, it provides the final answer

### Example Flow

```
User: "Should I take an umbrella today in Dallas?"

Agent Thought: I should check the weather in Dallas first.
Agent Action: {"function_name": "get_weather", "function_params": {"city": "Dallas"}}
PAUSE

System: Action_Response: Weather in Dallas is sunny

Agent Answer: No, you don't need an umbrella today in Dallas since it is sunny.
```

## Available Functions

Currently, the agent has access to:

- **get_weather(city: str)**: Returns weather for predefined cities
  - San Francisco → sunny
  - Seattle → rainy
  - Dallas → sunny
  - Plano → rainy
  - Others → unknown

## Customization

### Adding New Functions

1. Define your function in `sample_functions.py`
2. Add it to the `available_actions` dictionary in `ra_with_functions_test.py`
3. Update the system prompt in `prompts.py` to describe the new function

### Changing the Model

Edit the model parameter in the function calls:
```python
model="gpt-4"  # or "gpt-3.5-turbo", etc.
```

### Adjusting Loop Settings

In `ra_with_functions_test.py`, modify:
```python
max_turns = 5  # Maximum reasoning/action cycles
```

## Files Description

- **openai_module.py**: Wrapper functions for OpenAI API calls
- **prompts.py**: Contains the ReAct system prompt that guides the agent's behavior
- **sample_functions.py**: Function definitions that the agent can call
- **json_helpers.py**: Utilities for extracting and validating JSON from text responses
- **ra_with_functions_test.py**: Complete ReAct implementation with automatic function calling
- **ra_test.py**: Simpler ReAct test without function execution
- **hc_agent.py**: Basic example with hardcoded function call
- **test.py**: Basic OpenAI API connectivity test

## Notes

- The agent is configured to only answer weather-related questions
- Non-weather questions will be rejected by the system prompt
- The function calling uses JSON extraction to parse function calls from the model's responses
- Maximum of 5 turns to prevent infinite loops

## License

This is a tutorial project for learning purposes.

import os
import time
from openai import OpenAI

API_KEY = "put_your_api_key_here"
if not API_KEY:
    API_KEY = input("Paste your ChatGPT API key: ").strip()

client = OpenAI(api_key=API_KEY)

def generate_response(prompt, temperature=0.5):
  try:
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
    )

    return response.choices[0].message.content
  except Exception as e:
    return f"Error generating response: {str(e)}"

def temperature_prompt_activity():
  print("="*80)
  print("ADVANCED PROMPT ENGINEERING: TEMPERATURE & INSTRUCTION-BASED PROMPTS")
  print("="*80)
  print("1. How temperature affects AI creativity and randomness")
  print("2. How instruction-based prompts can control AI outputs")

  print("\n"+"-"*40)
  print("PART 1: TEMPERATURE EXPLORATION")
  print("-"*40)

  base_prompt=input("\nEnter a creative prompt (e.g., 'Write a short story about a robot learning how to paint'): ")

  print("\nGenerating responses with different temperature settings...")
  print("\n---LOW TEMPERATURE(0.1)-More Deterministic---")
  low_temp_response=generate_response(base_prompt, temperature=0.1)
  print(low_temp_response)

  time.sleep(1)

  print("\n---HIGH TEMPERATURE(0.9)-More Random/Creative---")
  high_temp_response=generate_response(base_prompt, temperature=0.9)
  print(high_temp_response)

  print("\n"+"-"*40)
  print("PART 2: INSTRUCTION-BASED PROMPTS")
  print("-"*40)

  print("\nNow, let's explore how specific instructions change the AI's output.")

  topic=input("\nChoose a topic (e.g., 'climate change, 'space exploration'): ")

  instructions=[
      f"Summarize the key facts about {topic} in 3-4 sentences.",
      f"Explain {topic} as if I'm a 10-year-old child.",
      f"Write a pro/con list about {topic}.",
      f"Create a fictional news headline from the year 2025 about {topic}."
  ]

  for i, instruction in enumerate(instructions, 1):
    print(f"\n---INSTRUCTION {i}: {instruction}---")
    response=generate_response(instruction, temperature=0.7)
    print(response)

    time.sleep(1)

  print("\n"+"-"*40)
  print("PART 3: CREATING YOUR OWN INSTRUCTION-BASED PROMPTS")
  print("-"*40)

  print("\nNow it's your turn! Create an instruction-based prompt and test it with different temperatures.")

  custom_instruction=input("\nEnter your instruction-based prompt: ")

  try:
    custom_temp=float(input("\nSet a temperature (0.1 to 1.0): "))
    if custom_temp<0.1 or custom_temp>1.0:
      print("Invalid temperature. Using default 0.7.")
      custom_temp=0.7
  except ValueError:
    print("Invalid temperature. Using default 0.7.")
    custom_temp=0.7

  print(f"\n---YOUR CUSTOM PROMPT WITH TEMPERATURE {custom_temp}---")
  custom_response=generate_response(custom_instruction, temperature=custom_temp)
  print(custom_response)

  print("\n"+"-"*40)
  print("REFLECTION QUESTIONS")
  print("-"*40)

  print("1. How did changing the temperature affect the creativty and variety in the AI's responses?")
  print("2. Which instruction-based prompt produced the most useful or interesting result? Why?")
  print("3. How might you combine specific instructions and temperatures settings in real applications?")
  print("4. What patterns did you notice in how the AI responsed to defferent types of instructions?")

def generate_streaming_response(prompt, temperature=0.5):
  try:
    print("\nStreaming response (press Ctrl+C to stop):")
    stream = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
        stream=True,
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="")
    print("\n")

  except Exception as e:
    print(f"\nError generating streaming response: {str(e)}")

if __name__ == "__main__":
  temperature_prompt_activity()
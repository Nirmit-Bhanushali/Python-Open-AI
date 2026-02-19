# Install the library
# pip install -q openai
from openai import OpenAI
print("✅ Universal AI Remote installed.")

# PASTE YOUR KEY HERE
from openai import OpenAI
my_key = "put your api key here. Don’t remove the quotation marks." 

# Connect to the 'Universal TV' (OpenRouter)
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=my_key,
)

print("✅ Connected to Server.")

# 1. Choose your model (The Brain)
model_name = "stepfun/step-3.5-flash:free"

# 2. Send the message (The Order)
response = client.chat.completions.create(
    model=model_name,
    messages=[
        {
            "role": "user",
            "content": "What is the function of a Mitochondria?"
        }
    ]
)

# 3. Print the result
print("🤖 AI Answer:")
print(response.choices[0].message.content)
# System: The "Director" (Sets the rules)
# User: The "Actor" (Asks the question)

messages = [
    {
        "role": "system",
        "content": " PUT THE SYSTEM PROMPT HERE "
    },
    {
        "role": "user",
        "content": "Explain what DNA is."
    }
]

print("📝 Persona defined.")

response = client.chat.completions.create(
    model=model_name,
    messages=messages
)

print("🕵️ Gangster AI says:")
print(response.choices[0].message.content)

# --- EXPERIMENT SETTINGS ---
topic = "What is the epitome of philosophy"
temp_val = 0.8  # <--- CHANGE THIS (Try 0.1, then 0.8)

print(f"🧪 Running with Temperature: {temp_val}...")

# Run the AI
response = client.chat.completions.create(
    model=model_name,
    messages=[{"role": "user", "content": topic}],
    temperature=temp_val,
)

print("\n💊 Suggested Name:")
print(response.choices[0].message.content)

import google.generativeai as genai

# Configure API key
genai.configure(api_key="AIzaSyCLQiU5u_rXkYr0ZjYqPT6h523G-eqpWtw")

# Use latest available model
model = genai.GenerativeModel("gemini-1.5-flash")

system_message = "You are a virtual assistant named Jarvis skilled in general tasks like Alexa and Google."
user_message = "What is coding?"

# Combine into one prompt
prompt = f"{system_message}\nUser: {user_message}"

# Send request
response = model.generate_content(prompt)

# Print AI reply
print(response.text)

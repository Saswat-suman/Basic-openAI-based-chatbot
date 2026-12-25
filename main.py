from dotenv import load_dotenv
from openai import OpenAI
import os
from openai import (
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APITimeoutError,
    APIError
)

#Load api key
load_dotenv()

api_key_free = os.getenv("OPENROUTER_API_KEY")

if not api_key_free:
    raise ValueError("OPENROUTER_API_KEY not found in environment variables. Please set it in your .env file.")

# Initialize opneai client using free openrouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key_free,
    timeout = 30,
    max_retries = 1
)

# stroing messages in a list to maintain the conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Keep your answers simple and clear."
    }
]

print("======================================")
print("           MY AI CHATBOT")
print("======================================")

# initializing the conversation loop
while True:
    user_message = input("You: ")

# Iniitalizing different chatbot commands and responses
    if user_message.lower() == "exit":
        print("Chatbot: Goodbye! Have a great day.")
        break
    if user_message.lower() == "help":
        print("Available commands:")
        print("- exit: Close the chatbot")
        print("- help: Show this help message")
        print("- clear: Clear the conversation history")
        continue
    if user_message.lower() == "clear":
        messages = messages[:1] # Keep only the system message
        print("Chatbot: Conversation history cleared.")
        continue

    if not user_message.strip():
        print("Chatbot: Please enter a valid message.")
        continue
    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )
# Send request to openai
    try:

        response = client.chat.completions.create(
            model = "openrouter/free",
            messages = messages,
            temperature = 0.8,
            max_tokens = 500
        )
        choice = response.choices[0]
        answer = choice.message.content

    # following was used for debugging purposes, but is commented out now
    # print("Finish reason:", choice.finish_reason)
    # print("Message role:", choice.message.role)
    # print("Message content:", repr(choice.message.content))
    # print("Full message:", choice.message)
        if not answer:
            print("\nThe model returned no text content.")
            print("Finsih reason:", choice.finish_reason)
            messages.pop()  # Remove the last user message if no answer is returned 
            continue
        messages.append({
            "role": "assistant",
            "content": answer
        })
# Keep only the last 21 messages (20 + system message)
        if len(messages) > 21:
            messages = [messages[0]] + messages[-20:]  
        print("\nChatbot:", answer, "\n")


    # debuggin code below in comments, ignored for now
    # if answer:
    #     messages.append({
    #         "role": "assistant",
    #         "content": answer
    #     })
    #     print("\nAI Response:")
    #     print(answer)
    # else:
    #     print("\nThe model returned no text content.")

    # ERROR HANDLING
    except AuthenticationError:
        print("Error: Your API key is invalid. Check your .env file.")
        messages.pop()

    except RateLimitError:
        print("Error: Rate limit or provider quota reached. Try again later.")
        messages.pop()

    except APITimeoutError:
        print("Error: The API request timed out. Try again.")
        messages.pop()

    except APIConnectionError:
        print("Error: Could not connect to the API. Check your internet.")
        messages.pop()

    except APIError as e:
        print("API error:", str(e))
        messages.pop()

    except Exception as e:
        print("Unexpected error:", type(e).__name__, str(e))
        messages.pop()

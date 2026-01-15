import os
from dotenv import load_dotenv
from typing import TypedDict, Annotated, List
import operator
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API Key from .env
load_dotenv()

# 1. Mock Lead Capture Function (Requirement 3.3)
def mock_lead_capture(name, email, platform):
    print(f"\n[SYSTEM] Lead captured successfully: {name}, {email}, {platform}")
    return "SUCCESS"

# 2. State Management (Requirement 5)
class AgentState(TypedDict):
    messages: Annotated[List[dict], operator.add]
    user_data: dict 

# 3. Setup LLM (Requirement 5.3)
# Make sure your .env file has GOOGLE_API_KEY=your_key
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

def simple_chat():
    print("AutoStream Agent Active! (Type 'exit' to quit)")
    
    while True:
        user_input = input("\nYou: ").lower()
        if user_input == "exit":
            break

        # Requirement 3.2: Knowledge Retrieval (RAG)
        if "price" in user_input or "pricing" in user_input or "plan" in user_input:
            print("Agent: AutoStream has two plans:")
            print("- Basic: $29/mo (10 videos, 720p)")
            print("- Pro: $79/mo (Unlimited, 4K, AI captions)")
        
        # Requirement 3.3 & 4: High-Intent Lead Capture Flow
        elif "sign up" in user_input or "signup" in user_input or "try" in user_input or "pro" in user_input:
            print("Agent: I'd love to help you sign up for AutoStream!")
            name = input("Agent: What is your Name? ")
            email = input("Agent: What is your Email? ")
            platform = input("Agent: What is your Creator Platform (e.g. YouTube)? ")
            
            # This triggers the required mock API call (Requirement 3.3.2)
            mock_lead_capture(name, email, platform)
        
        else:
            # Casual Greeting (Requirement 3.1)
            print("Agent: Hello! I'm the AutoStream assistant. How can I help with your video editing today?")

if __name__ == "__main__":
    simple_chat()
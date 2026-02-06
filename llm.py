import os
import getpass
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")


if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    google_api_key=GEMINI_API_KEY,
    temperature=0
)



#openAI

# from langchain.chat_models import 
# import os
# from dotenv import load_dotenv

# load_dotenv()

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# if not OPENAI_API_KEY:
#     raise ValueError("OPENAI_API_KEY not found in environment variables")

# # Create OpenAI chat model
# llm = ChatOpenAI(
#     model_name="gpt-3.5-turbo",  # or "gpt-4" if you have access
#     temperature=0,
#     openai_api_key=OPENAI_API_KEY
# )



print(f"LLM Printing:",llm)

import os
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model=genai.GenerativeModel("gemini-3-flash-preview")
response=model.generate_content("Create a ticket and directly connect it with my")


print(response.text)
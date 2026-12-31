from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import GOOGLE_API_KEY

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=GOOGLE_API_KEY,
    timeout=60,
    max_retries=1
)

print("Sending request to Gemini...")

response = llm.invoke(
    "Reply with exactly: Gemini connection successful."
)

print("Response:", response.text)
print("Gemini chat test completed!")
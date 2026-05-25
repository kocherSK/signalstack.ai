from google import genai

client = genai.Client(
     api_key="AIzaSyDcsGKth_P1637UFxoCUog-R2hlEGtBy5k"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello"
)

print(response.text)
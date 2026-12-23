import os
from openai import OpenAI

API_KEY = os.getenv("ABLIHUB_API_KEY", "ah-live-YOUR_TOKEN")

client = OpenAI(
    base_url="https://abliteratedhub.com/v1",
    api_key=API_KEY,
)

if __name__ == "__main__":
    stream = client.chat.completions.create(
        model="abli-1",
        messages=[
            {"role": "user", "content": "Explain weight abliteration in 3 concise bullet points."}
        ],
        stream=True,
    )
    for chunk in stream:
        content = getattr(chunk.choices[0].delta, "content", None)
        if content:
            print(content, end="", flush=True)
    print()

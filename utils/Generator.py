import requests

def GenerateAnswer(Query, TopChunks, Model="mistral-7b-instruct-v0.1"):
    Context = "\n\n".join([Chunk["Content"] for Chunk in TopChunks])
    Prompt = f"Answer the following question using the context below.\n\nContext:\n{Context}\n\nQuestion:\n{Query}"

    Response = requests.post(
        "http://localhost:1234/v1/chat/completions",
        headers={"Content-Type": "application/json"},
        json={
            "model": Model,
            "messages": [{"role": "user", "content": Prompt}],
            "temperature": 0.2
        }
    )

    return Response.json()["choices"][0]["message"]["content"].strip()
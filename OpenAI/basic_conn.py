# Connect to openai and execute simple query
import os
from dotenv import load_dotenv
from openai import OpenAI

def query_opanai():
    print("Connecting openai")
    client=OpenAI()
    print("client=",client)
    response = client.chat.completions.create(
        model = 'gpt-4o-mini',
        max_completion_tokens=100,

        # provide prompt
        messages=[{"role":"user","content":"tell me about rag in nutshell"}]
    )
    print(response.choices[0].message.content)
    

def main():
    print("Starting main") 
    load_dotenv()
    # Calling openai connecting function
    query_opanai();

if __name__ == "__main__":
    main()
from openai import OpenAI

client=OpenAI(
    base_url='http://localhost:11434/v1',
    api_key="ollama"
)


ask=input('enter the question')
response=client.chat.completions.create(
    model='llama3',
    messages=[{"role":"user","content":ask}]
)

#print(response['message']['content'])

print(response.choices[0].message.content)
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Azure OpenAI configuration
api_key = os.getenv("OPENAI_API_KEY")

# Creating an Azure OpenAI Client
client = OpenAI(api_key=api_key)

# The below code uploads and validates the training data, the purpose defines the purpose of the file.
with open("training-data.jsonl", "rb") as training_file:
    ft_file = client.files.create(
        file=training_file,
        purpose="fine-tune"
    )

# ft_file is the API response which contains the metadata about the file including the file id.
print("File uploaded successfully!")
print("Training File ID:", ft_file.id)

#Creating the fine-tuning job with SDK

ft_filejob = client.fine_tunign.jobs.create(
    training_file = ft_file.id,
    model = "gpt-3.5-turbo"
)

print(ft_filejob)
print("Fine-tuning job ID:", ft_filejob.id)
# we can use the ft_filejob.id to track the progress of the fine-tuning job.

#Checking the status of the fine-tuning job
response = client.fine_tuning.jobs.retrieve(ft_filejob.id)

print("Job ID:", response.id)
print("Job Status:", response.status)
print("Trained Tokens", response.training_file)

#Tracking the events to monitor progress (in a granular level)
#Refresh this code till you see the `The job has successfully completed` message.
response = client.fine_tuning.jobs.list_events(ft_filejob.id)
events = response.data
events.reverse() #for ascendind order
for event in events:
    print(event.message)

#Retrieve ID and Test Fine-tuned Model
response = client.fine_tuning.jobs.retrieve(ft_filejob.id)
fine_tuned_model_id = response.fine_tuned_model
print("Fine-tuned Model ID:", fine_tuned_model_id)

#Using the finetuned model ID to generate completions
completion = client.chat.completions.create(
    model = fine_tuned_model_id,
    messages = [
        {"role": "system", "content": "You are a factual chatbot that answers questions about elements in the periodic table using a limerick."},
        {"role": "user", "content": "Tell me about Carbon"}
    ]
)

print("Completion:", completion.choices[0].message.content)


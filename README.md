# LLM Finetuning Using OpenAI

This repository demonstrates a simple example of finetuning the gpt-3.5-turbo model using OpenAI. 

*Note :* Not all LLM models can be finetuned.

## How Finetuning is performed?
**Step 1 : Preparing the Dataset**
- The dataset used satisfies the OpenAI chat completion requirements since it the suggested format for [single-turn response](https://platform.openai.com/docs/guides/fine-tuning/preparing-your-dataset?WT.mc_id=academic-105485-koreyst) (chat completion). (We used this here)
- *Note :* For multi-turn conversational content that includes a weight parameter to signal which messages should be used , we can follow the [multi-turn example format](https://platform.openai.com/docs/guides/fine-tuning/multi-turn-chat-examples?WT.mc_id=academic-105485-koreyst).
- Each record is given in a single line to meet the specified requirements (jsonl format).

**Step 2 : Uploading the Dataset**
- Uploading the dataset using openai api which then validates the data.

**Step 3 : Creating the finetuning job with the SDk**
- We can get the filejob which we can later use to track the progress of the events.

**Step 4 : Track events to monitor progress**
- Refersh the code until `The job has successfully completed` message displays.

**Step 5 : Retrive the Finetuned model ID and test the model for completion tasks**.

## 🚀 Azure Resource Setup
**Prerequisite:** An active Azure subscription.  

1️⃣ **Create an Azure OpenAI Resource**
- Go to Azure Portal.
- Search for **Azure OpenAI** and click **Create**.
- Select:
   - **Subscription:** Your Azure subscription.
   - **Resource Group:** Create or use an existing one.
   - **Region:** Choose a supported region (e.g., East US).
   - **Name:** Unique resource name.
- Review and create the resource.  

2️⃣ **Deploy a Model**
- Open the created resource.
- Select **Explore** and **Deploy**.
- Create a deployment with:
     - **Model:** GPT-4 or GPT-4o (depending on requirements).
     - **Deployment Name:** e.g., function-call-model.
     - **API Version:** Latest available.  

3️⃣ **Retrieve Keys & Endpoints**
- In the left-hand menu, select **Keys** and **Endpoint**.
- Copy:
   - **Endpoint** (e.g., https://your-resource-name.openai.azure.com/).
   - **API Key** (Key 1 or Key 2).

## 🛠 Installation & Setup  

1️⃣ **Clone the Repository**
```bash
git clone https://github.com/Akshidha-Unni/Function-Calling-using-Azure-AI.git
cd Function-Calling-using-Azure-AI
```

2️⃣ **Install Dependencies**
```bash
python3 -m venv venv
source venv/bin/activate  # For Linux/Mac
venv\Scripts\activate     # For Windows
pip install -r requirements.txt
```

3️⃣ **Set Up Environment Variables**  
Create a .env file in the project root based on .env_example:
```bash
OPENAI_API_KEY="your-api-key"
API_BASE="your-api-base-url"
AZURE_OPENAI_DEPLOYMENT="your-deployment-name"
```

▶️ **Running the Script**  
Run the main Python script:
```bash
python openai-llm-finetuning.py
```
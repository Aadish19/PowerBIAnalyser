# PowerBIAnalyser
This project focuses on analysing Power BI files and generating insights in response to user-provided questions or prompts. It takes a Power BI model exported in JSON format (via the Tabular Editor tool), processes it using a provided AI key, and delivers answers based on the analysis of the file.

------------------------------------------------------------------

# How to start using this

## Step 1: Provide API key
In backend -> app -> config.py  <br>
Paste your api key of Gemini/OpenAI

## Step 2: In CMD, go to frontend folder 
Type:
npm install  <- this will install all dependencies <br>
npm start     <- this will start fronted server

## Step 3: In CMD, go to backend folder 
Type: 
pip install -r requirements.txt     <- This command will install all dependencies <br>
uvicorn app.main:app --reload        <- This will start backend services under FastAPI

## Step 4: Server
You can run the server on localhost:3000 <br>
Otherwise, under frontend terminal, where frontend server is started you will get the localhost server

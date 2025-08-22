# Research Brief API (FastAPI + OpenAI + Tavily + MongoDB Atlas)

## Quickstart

1. Unzip the folder `research_brief_app_final.zip`.
2. Edit the `.env` file and set `MONGO_URI` to your MongoDB Atlas connection string (include username & password).
3. (Optional) Update API keys in `.env` if you want to use different ones.
4. Create a virtual environment and install dependencies:

    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

5. Start the server:

    uvicorn app.main:app --reload

6. API endpoints:
    - POST /api/research  -> create research brief. Body JSON: {"topic": "your topic"}
    - GET  /api/research/all -> list stored briefs
    - GET  /api/research/{id} -> get brief by id

## Notes
- This project uses the Tavily search API. If the default Tavily endpoint fails, set `TAVILY_API_URL` in `.env` to the correct endpoint.
- The generated brief is stored in MongoDB Atlas in the `briefs` collection.

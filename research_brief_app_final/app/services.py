import os
import requests
import openai
from datetime import datetime
from app.db import briefs_collection
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
TAVILY_API_KEY = os.getenv('TAVILY_API_KEY')
TAVILY_API_URL = os.getenv('TAVILY_API_URL', 'https://api.tavily.com/v1/search')

if not OPENAI_API_KEY:
    raise ValueError('OPENAI_API_KEY missing in environment')
openai.api_key = OPENAI_API_KEY

def tavily_search(query: str, k: int = 5):
    """Call Tavily search API. Returns a list of results (dicts)."""
    headers = { 'Authorization': f'Bearer {TAVILY_API_KEY}'} if TAVILY_API_KEY else {}
    try:
        resp = requests.get(TAVILY_API_URL, params={'q': query, 'k': k}, headers=headers, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        if isinstance(data, dict) and 'results' in data:
            return data['results']
        if isinstance(data, list):
            return data
        return []
    except Exception as e:
        print('Tavily search error:', e)
        return []

def call_openai_summarize(query: str, search_results: list):
    prompt = f"""You are a concise research assistant.
Create a structured research brief for the topic below. Include: short thesis, 3-6 key findings (bullet points), and a short methodology. Use the provided search results as evidence and include source links where applicable.

Topic: {query}

Search results (top {len(search_results)}):
{search_results}

Produce JSON with keys: thesis, key_findings (list), methodology, references (list of {{url, title}}).
"""

    try:
        resp = openai.ChatCompletion.create(
            model=os.getenv('OPENAI_MODEL', 'gpt-4o-mini'),
            messages=[{'role':'system','content':'You are a research assistant.'},
                      {'role':'user','content':prompt}],
            temperature=0.0,
            max_tokens=800,
        )
        content = resp['choices'][0]['message']['content'].strip()
        return content
    except Exception as e:
        print('OpenAI error:', e)
        return None

def generate_and_store_brief(topic: str):
    results = tavily_search(topic, k=5)
    summary_text = call_openai_summarize(topic, results)
    now = datetime.utcnow().isoformat() + 'Z'
    doc = {
        'topic': topic,
        'search_results': results,
        'summary_text': summary_text,
        'created_at': now,
    }
    inserted = briefs_collection.insert_one(doc)
    doc['id'] = str(inserted.inserted_id)
    return doc

def list_briefs():
    out = []
    for d in briefs_collection.find().sort('created_at', -1):
        d['id'] = str(d.get('_id'))
        d.pop('_id', None)
        out.append(d)
    return out

def get_brief_by_id(brief_id: str):
    from bson.objectid import ObjectId
    try:
        d = briefs_collection.find_one({'_id': ObjectId(brief_id)})
        if not d:
            return None
        d['id'] = str(d.get('_id'))
        d.pop('_id', None)
        return d
    except Exception:
        return None

import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import requests
import openai

load_dotenv()
BING_API_KEY = os.getenv('BING_API_KEY')
BING_ENDPOINT = os.getenv('BING_ENDPOINT')  # e.g. https://api.bing.microsoft.com
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

app = FastAPI(title='MindScout API')

class Query(BaseModel):
    q: str

@app.post('/search')
async def search(qry: Query):
    if not BING_API_KEY or not BING_ENDPOINT:
        raise HTTPException(status_code=500, detail='BING_API_KEY and BING_ENDPOINT must be set in environment variables')

    # Call Bing Web Search
    headers = {'Ocp-Apim-Subscription-Key': BING_API_KEY}
    params = {'q': qry.q, 'count': 5, 'textDecorations': True, 'textFormat': 'HTML'}
    try:
        resp = requests.get(f"{BING_ENDPOINT}/v7.0/search", headers=headers, params=params, timeout=10)
        resp.raise_for_status()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f'Bing API error: {e}')

    data = resp.json()
    results = []
    web_pages = data.get('webPages', {}).get('value', [])
    for item in web_pages:
        results.append({'name': item.get('name'), 'snippet': item.get('snippet'), 'url': item.get('url')})

    summary = None
    if OPENAI_API_KEY and results:
        # Create a short summary using OpenAI
        try:
            combined = "\n\n".join([f"Title: {r['name']}\nSnippet: {r['snippet']}\nURL: {r['url']}" for r in results])
            prompt = f"Summarize the following search results into 3 short bullet points (one idea per bullet):\n\n{combined}\n\nBullets:"
            completion = openai.ChatCompletion.create(
                model='gpt-4o-mini',
                messages=[{'role':'user','content':prompt}],
                max_tokens=200,
                temperature=0.0
            )
            summary = completion.choices[0].message.content.strip()
        except Exception as e:
            # If summarization fails, continue without it
            summary = None

    return {'query': qry.q, 'summary': summary, 'results': results}

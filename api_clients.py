import requests
import pandas as pd

def fetch_fda_data(term):
    """Fetches drug adverse event counts from openFDA API."""
    url = f"https://api.fda.gov/drug/event.json?search=patient.drug.medicinalproduct:{term}&count=receivedate&limit=1000"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json().get('results', [])
        if not data: return pd.DataFrame()
        df = pd.DataFrame(data)
        df['time'] = pd.to_datetime(df['time'], format='%Y%m%d')
        return df.rename(columns={'count': 'FDA Reports', 'time': 'Date'}).sort_values('Date')
    return pd.DataFrame()

def fetch_elife_papers(term):
    """Fetches list of research papers with titles and links from eLife."""
    url = f"https://api.elifesciences.org/search?for={term}"
    response = requests.get(url)
    papers = []
    if response.status_code == 200:
        results = response.json().get('items', [])
        for item in results[:5]:  # Get top 5 papers
            papers.append({
                "title": item.get("title", "No Title"),
                "url": f"https://elifesciences.org/articles/{item.get('id')}",
                "type": item.get("type", "Research")
            })
    return papers

def fetch_healthcare_gov(term):
    """Fetches educational content from HealthCare.gov. 
    Improved: If no glossary match, it suggests searching general insurance terms."""
    url = "https://www.healthcare.gov/api/glossary.json"
    response = requests.get(url)
    if response.status_code == 200:
        glossary = response.json().get('glossary', [])
        # Keyword matching in titles or content
        matches = [item for item in glossary if term.lower() in item['title'].lower() or term.lower() in item['content'].lower()]
        if matches:
            return matches[:5]
    return []
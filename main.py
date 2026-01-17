from fastapi import FastAPI,Request, HTTPException,Form,Query
from fastapi.templating import Jinja2Templates
from websites import GOV_DATA
from fastapi.responses import HTMLResponse
from schemas import SearchResponse,GovSite
app=FastAPI()

templates=Jinja2Templates(directory="templates")


# --- CATEGORY MAPPING ---
CATEGORY_MAP = {
    "transportation": "transportation",
    "transport": "transportation",
    "yatayat": "transportation",
    "यातयात": "transportation",
    "energy": "energy",
    "urja": "energy",
    "ऊर्जा": "energy",
    "finance": "finance",
    "artha": "finance",
    "अर्थ": "finance",
    "education": "education",
    "shiksha": "education",
    "शिक्षा": "education",
    "health": "health",
    "swasthya": "health",
    "स्वास्थ्य": "health",
    "loksewa": "public service commission", # Maps loksewa to the official name
    "psc": "public service commission",
    "technology": "education",
    "vigyan": "education",
    "iost": "education",
    "tu": "education",
    "university": "education"
    }

@app.get("/api/site")
async def get_all():
    return GOV_DATA

@app.get("/",response_class=HTMLResponse,include_in_schema=False)
async def get_all_sites(request: Request):
    return templates.TemplateResponse("home.html",
       {"request": request, "results": None}
    )


@app.post("/search", response_class=HTMLResponse, include_in_schema=False)
async def search_results(request: Request, search_query: str = Form(...)):
    raw_query = search_query.lower().strip()
    
    # 1. Check the map for synonyms, otherwise use raw input
    search_term = CATEGORY_MAP.get(raw_query, raw_query)
    
    # 2. Filter using the translated term
    results = [
        site for site in GOV_DATA 
        if search_term in site["name"].lower() or 
           search_term in site["description"].lower()
    ]
    
    return templates.TemplateResponse("home.html", {
        "request": request, 
        "results": results, 
        "query": search_query
    })

# Example: /api/site/transport
@app.get("/api/site/{name}")
async def get_site_api(name: str):
    raw_query = name.lower().strip()
    
    # Use the same map logic for the API
    search_term = CATEGORY_MAP.get(raw_query, raw_query)
    
    matches = [
        s for s in GOV_DATA 
        if search_term in s["name"].lower() or 
           search_term in s["description"].lower()
    ]
    
    if not matches:
        raise HTTPException(status_code=404, detail="No matching website found")
        
    return {
        "query": name,
        "translated_term": search_term,
        "results_count": len(matches),
        "data": matches
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
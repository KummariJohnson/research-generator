from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services import generate_and_store_brief, list_briefs, get_brief_by_id

router = APIRouter()

class BriefRequest(BaseModel):
    topic: str

@router.post("/research", response_model=dict)
def create_research(req: BriefRequest):
    try:
        brief = generate_and_store_brief(req.topic)
        return {"status": "ok", "brief": brief}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/research/all", response_model=list)
def all_briefs():
    try:
        return list_briefs()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/research/{brief_id}", response_model=dict)
def read_brief(brief_id: str):
    try:
        b = get_brief_by_id(brief_id)
        if not b:
            raise HTTPException(status_code=404, detail="Brief not found")
        return b
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

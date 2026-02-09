from typing import Dict , List
from pydantic import  BaseModel



class ClientResult(BaseModel):
    extractedFields :Dict[str ,str]
    missingFields:List[str]
    recommendedRoute:str
    reasoning : str



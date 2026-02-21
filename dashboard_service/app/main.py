from fastapi import FastAPI, Depends
from fastapi.security import HTTPBearer
from common.jwt_utils import verify_token
from dashboard_service.app.core.config  import setting


app=FastAPI()

security=HTTPBearer()

def get_current_user(credentianls=Depends(security)):
    print("credentianls",credentianls)
    return verify_token(credentianls,setting)



@app.post('/dashboard')
def dashboard(user=Depends(get_current_user)):
    return {"result":"homr page !"}
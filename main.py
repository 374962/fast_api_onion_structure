from fastapi import FastAPI,APIRouter
from presentation.api.routers.task import router as task



app = FastAPI(docs_url = "/",openapi_url = "/oapi.json")



app.include_router(task)
from fastapi import FastAPI,APIRouter
from presentation.api.routers.task import router as task



app = FastAPI()



app.include_router(task)